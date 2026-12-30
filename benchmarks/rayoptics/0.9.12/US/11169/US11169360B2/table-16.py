"""Miniature camera lens, 7 elements, 4.03 mm, f/1.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.4966, -0.024761, 0.067604, -0.19778, 0.29814, -0.27212, 0.14657, -0.045014, 0.0071938, -0.00045357),
    2: (0.1104, -0.048909, 0.34327, -1.2704, 2.5694, -3.045, 2.1691, -0.91395, 0.20979, -0.020202),
    3: (-0.6144, -0.034014, 0.35189, -1.5608, 3.5408, -4.6128, 3.6214, -1.6942, 0.43476, -0.047067),
    4: (0.1867, -0.015054, 0.41234, -2.7283, 8.4219, -15.084, 16.582, -10.978, 4.0024, -0.61704),
    5: (0.7796, 0.03874, 0.03456, -0.54067, 2.1344, -4.5283, 5.8873, -4.6061, 1.9964, -0.37381),
    6: (99.0, -0.12455, 0.51992, -2.1715, 7.1706, -15.968, 22.818, -19.909, 9.5852, -1.9429),
    8: (-28.8441, 0.018421, -0.26773, 2.599, -11.821, 33.123, -58.761, 63.991, -38.934, 10.067),
    9: (-5.0378, -0.12326, 0.7528, -4.7027, 21.172, -59.726, 104.91, -111.7, 66.059, -16.681),
    10: (8.6447, -0.053598, 0.088851, -0.46941, 1.8891, -4.7181, 6.6041, -5.1481, 2.0004, -0.28019),
    11: (99.0, 0.01366, -0.018534, 0.0040463, 0.14595, -0.3803, 0.35088, -0.1445, 0.025309, -0.001381),
    12: (5.6955, 0.12092, -0.73231, 2.8777, -7.2424, 11.191, -10.687, 6.136, -1.9272, 0.2529),
    13: (1.0326, 0.13134, -0.25651, 0.61751, -1.0966, 1.1943, -0.80072, 0.32476, -0.07263, 0.006825),
    14: (-2.3127, -0.055993, 0.080402, -0.040809, -0.0023328, 0.010697, -0.004416, 0.00081367, -7.0342e-05, 2.2265e-06),
    15: (-99.0, -0.093867, 0.090935, -0.069225, 0.036165, -0.013075, 0.0031403, -0.0004639, 3.7358e-05, -1.2399e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.7842, 0.4239, 1.55),  # 1
    (2.7188, 0.0881, None),
    (2.7472, 0.25, 1.67),
    (1.6688, 0.0948, None),
    (1.9058, 0.6759, 1.55),  # 5
    (20.3756, 0.0752, None),
    (0.0, 0.0546, None),
    (2.8196, 0.25, 1.67),
    (2.7317, 0.2342, None),
    (6.0521, 0.2759, 1.54),  # 10
    (48.9534, 0.3617, None),
    (-3.6365, 0.341, 1.64),
    (-2.6315, 0.556, None),
    (-3.5753, 0.25, 1.54),
    (5.6206, 0.7686, None),  # 15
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
