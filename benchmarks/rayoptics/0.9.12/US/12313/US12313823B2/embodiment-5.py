"""Wide-angle lens, 5 elements, 0.86 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.043  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    4: (-47.071, 0.030611, -0.0066133, 0.00019298, 0.00024398, -5.9518e-05, 6.0128e-06, -2.3539e-07),
    5: (2.1906, 0.19822, -0.22371, 0.24851, -0.18754, 0.082815, -0.018832, 0.0016342),
    8: (0.24244, -0.053074, 0.048626, -0.12358, 0.18772, -0.15125, 0.057395, -0.0083677),
    9: (-0.75973, -0.23356, 0.067644, 0.13177, -0.68367, 0.96251, -0.60045, 0.1352),
    10: (-0.75973, -0.23356, 0.067644, 0.13177, -0.68367, 0.96251, -0.60045, 0.1352),
    11: (-7.2671, 0.047968, -0.11986, 0.21027, -0.19767, 0.10371, -0.028589, 0.0031232),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -8.233, None),  # 1
    (13.464, 1.0, 1.7125),
    (2.941, 2.315, None),
    (-3.06, 1.042, 1.544),
    (2.999, 2.677, None),  # 5
    (3.339, 1.247, 1.8697),
    (-6.53, 0.334, None),
    (3.446, 0.815, 1.6613),
    (0.626, 0.0, None),
    (0.626, 1.645, 1.544),  # 10
    (-2.746, 0.5, None),
    (0.0, 0.4, 1.5233),
    (0.0, 0.3, None),
    (0.0, 0.4, 1.5168),
    (0.0, 0.199, None),  # 15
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
