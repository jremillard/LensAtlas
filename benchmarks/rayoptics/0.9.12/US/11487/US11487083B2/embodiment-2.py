"""Wide-angle lens, 5 elements, 1.655 mm, f/2.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.083  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (10.0, 0.4776, -0.41305, 0.29135, -0.052598, -0.031712, 0.0, 0.0, 0.0, 0.0),
    2: (-21.749, 0.80383, -0.4959, 6.2765, -52.384, 234.41, -553.84, 687.05, -358.4, 0.0),
    3: (-27.567, 0.13146, -0.30585, -0.3891, 0.96675, -13.692, 0.0, 0.0, 0.0, 0.0),
    4: (-0.017935, -0.12704, -1.4089, 5.679, -15.187, 6.1099, 31.359, -48.394, 0.0, 0.0),
    5: (-14.842, -0.41856, -1.4389, 4.9425, -15.445, 42.721, -98.345, 96.658, 0.0, 0.0),
    6: (-10.128, -0.02824, -1.1529, 2.9483, -4.1003, 3.0501, -1.2891, 0.46408, 0.0, 0.0),
    7: (5.875, 0.31779, -0.89257, 1.2423, -0.92386, 0.28081, 0.0, 0.0, 0.0, 0.0),
    8: (-1.4159, 0.43818, -1.396, 2.6727, -3.1618, 2.1179, -0.60754, -0.0385, 0.041624, 0.0),
    9: (-4.2398, -0.098174, -0.42627, 0.80989, -0.83405, 0.45136, -0.11805, 0.011848, 0.0, 0.0),
    10: (-3.1422, -0.1524, -0.031883, 0.18714, -0.22689, 0.15197, -0.062021, 0.015304, -0.0021003, 0.00012339),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-15.664, 0.511, 1.5444),  # 1
    (2.458, 0.353, None),
    (4.622, 0.819, 1.5444),
    (-0.86, 0.06, None),
    (-45.412, 0.21, 1.661),  # 5
    (4.321, 0.129, None),
    (-1.852, 0.986, 1.5444),
    (-0.921, 0.096, None),
    (1.161, 0.417, 1.661),
    (0.659, 0.5, None),  # 10
    (0.0, 0.21, 1.5168),
    (0.0, 0.292, None),  # 12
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
