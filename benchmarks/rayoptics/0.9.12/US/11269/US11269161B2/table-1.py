"""Miniature camera lens, 6 elements, 4.03 mm, f/2.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (-1.582, 0.075, -0.258, 1.253, -3.508, 5.855, -5.834, 3.178, -0.731),
    2: (-25.457, -0.177, 0.716, -2.193, 4.628, -6.854, 6.735, -3.852, 0.945),
    3: (19.937, -0.276, 1.024, -2.96, 6.522, -10.604, 11.802, -7.686, 2.129),
    4: (4.678, -0.089, -0.138, 3.346, -15.924, 39.8, -56.408, 43.028, -13.739),
    5: (1.565, -0.131, -0.175, 2.173, -9.751, 22.839, -30.105, 21.166, -6.119),
    6: (7.803, -0.122, -0.249, 2.091, -7.33, 13.726, -14.532, 8.203, -1.901),
    7: (-22.475, -0.149, 0.23, -0.539, 0.889, -0.917, 0.532, -0.16, 0.02),
    8: (-16.657, -0.18, 0.256, -0.531, 0.772, -0.69, 0.356, -0.096, 0.011),
    9: (-73.586, 0.035, -0.057, 0.008, 0.014, -0.014, 0.006, -0.001, 0.0),
    10: (-1.936, 0.145, -0.122, 0.071, -0.028, 0.007, -0.001, 0.0, 0.0),
    11: (-6.753, -0.067, -0.076, 0.102, -0.046, 0.011, -0.002, 0.0, 0.0),
    12: (-4.259, -0.14, 0.062, -0.021, 0.006, -0.001, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.547, 0.528, 1.546),  # 1
    (4.444, 0.063, None),
    (4.715, 0.205, 1.667),
    (2.644, 0.262, None),
    (4.148, 0.274, 1.546),  # 5
    (5.577, 0.413, None),
    (2.458, 0.238, 1.645),
    (2.258, 0.413, None),
    (7.388, 0.447, 1.546),
    (-2.059, 0.515, None),  # 10
    (-2.367, 0.34, 1.546),
    (2.972, 0.1, None),
    (0.0, 0.11, 1.518),
    (0.0, 0.69, None),  # 14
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
