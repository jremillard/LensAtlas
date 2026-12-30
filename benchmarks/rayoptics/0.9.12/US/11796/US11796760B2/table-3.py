"""Camera lens, 5 elements, 19 mm, f/2.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.95  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (-0.65434, 0.0003, 0.0, 0.0, 0.0, 0.0),
    6: (-1.10165, 0.00071, -2e-05, 0.0, 0.0, 0.0),
    7: (-99.0, -0.00144, 0.00012, 0.0, 0.0, 0.0),
    8: (0.04811, -0.00332, 1e-05, -1e-05, 0.0, 0.0),
    9: (0.03444, -0.00286, 0.00019, -1e-05, 0.0, 0.0),
    10: (71.93392, -0.00288, 0.00032, -2e-05, 0.0, 0.0),
    11: (-0.24152, -0.00277, -6e-05, 4e-05, -1e-05, 0.0),
    12: (-0.0475, -0.00558, 0.00034, 0.0001, 2e-05, -1e-05),
    13: (-1.13402, -0.00556, 0.0003, 9e-05, 1e-05, 0.0),
    14: (-7.13739, -0.00358, -1e-05, 4e-05, 1e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 6.0, None),  # 1
    (0.0, 6.0, 1.723),
    (0.0, 4.0, 1.723),
    (0.0, 2.35, None),
    (4.96, 2.341, 1.534),  # 5
    (-15.58, 0.1, None),
    (-94.88, 0.888, 1.639),
    (4.14, 1.242, None),
    (3.95, 0.961, 1.671),
    (33.13, 0.1, None),  # 10
    (13.7, 0.5, 1.639),
    (3.01, 1.228, None),
    (6.25, 0.899, 1.544),
    (10.61, 8.353, None),
    (0.0, 0.21, 1.519),  # 15
    (0.0, 1.174, None),  # 16
]


def build(table, distance=1e10):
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
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
