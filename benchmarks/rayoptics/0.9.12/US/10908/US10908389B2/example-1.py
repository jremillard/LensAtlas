"""Miniature camera lens, 6 elements, 5.2 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.187, 0.008, -0.007, 0.023, -0.029, 0.009, 0.007, -0.006),
    2: (-12.289, -0.173, 0.491, -0.917, 1.13, -0.858, 0.354, -0.062),
    3: (4.423, -0.242, 0.792, -1.392, 1.612, -1.054, 0.312, -0.018),
    4: (4.708, -0.228, 0.706, -1.389, 2.204, -2.412, 1.746, -0.597),
    5: (-11.724, -0.071, -0.039, 0.197, -0.464, 0.744, -0.543, 0.139),
    6: (-22.915, 0.101, -0.526, 1.197, -2.056, 2.361, -1.533, 0.403),
    7: (22.543, -0.066, -0.204, 0.332, -0.495, 0.374, -0.132, 0.0),
    8: (-23.337, -0.048, -0.129, 0.236, -0.223, 0.132, -0.042, 0.005),
    9: (-13.49, -0.101, 0.077, 0.002, -0.03, 0.017, -0.004, 0.0),
    10: (-12.622, -0.162, 0.151, -0.09, 0.028, -0.004, 0.0, 0.0),
    11: (12.405, -0.378, 0.304, -0.156, 0.049, -0.009, 0.001, 0.0),
    12: (0.223, -0.252, 0.151, -0.075, 0.03, -0.006, 0.001, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.422, 0.725, 1.544),  # 1
    (5.626, 0.05, None),
    (5.168, 0.23, 1.65),
    (2.363, 0.185, None),
    (1.93, 0.234, 1.544),  # 5
    (2.219, 0.985, None),
    (-5.182, 0.35, 1.65),
    (-3.717, 0.22, None),
    (-2.019, 0.563, 1.65),
    (-3.01, 0.1, None),  # 10
    (8.045, 0.45, 1.516),
    (2.923, 0.046, None),
    (0.0, 0.21, 1.519),
    (0.0, 0.751, None),  # 14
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
