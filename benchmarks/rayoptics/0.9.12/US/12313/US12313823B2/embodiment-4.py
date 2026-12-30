"""Wide-angle lens, 5 elements, 0.902 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.045  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    4: (-90.0, 0.032182, -0.0081052, 0.00040479, 0.00023396, -5.9518e-05, 6.0128e-06, -2.3539e-07),
    5: (0.3619, 0.15621, -0.1903, 0.22794, -0.18374, 0.082815, -0.018832, 0.0016342),
    8: (-0.97521, -0.057188, 0.049728, -0.12366, 0.18877, -0.15125, 0.057395, -0.0083677),
    9: (-0.7489, -0.29034, 0.069228, 0.12308, -0.68529, 0.96251, -0.60045, 0.1352),
    10: (-0.7489, -0.29034, 0.069228, 0.12308, -0.68529, 0.96251, -0.60045, 0.1352),
    11: (-2.1875, 0.038298, -0.10043, 0.18856, -0.18975, 0.10371, -0.028589, 0.0031232),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -8.296, None),  # 1
    (12.711, 1.0, 1.7175),
    (3.008, 2.352, None),
    (-4.704, 0.861, 1.544),
    (2.016, 2.463, None),  # 5
    (3.368, 1.656, 1.8887),
    (-6.648, 0.205, None),
    (4.166, 0.733, 1.6613),
    (0.636, 0.0, None),
    (0.636, 1.681, 1.544),  # 10
    (-2.166, 0.5, None),
    (0.0, 0.4, 1.5233),
    (0.0, 0.3, None),
    (0.0, 0.4, 1.5168),
    (0.0, 0.531, None),  # 15
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))
