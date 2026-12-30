"""Miniature camera lens, 7 elements, 4.02 mm, f/1.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (-1.5984, 0.02201, 0.00112, -0.0095, 0.00713, -0.0076, 0.00279, -0.0002, 0.0),
    2: (0.0, -0.0267, -0.08, 0.12037, -0.1085, 0.07767, -0.0361, 0.00741, 0.0),
    3: (0.0, 0.01852, -0.0944, 0.1151, -0.0877, 0.07128, -0.0433, 0.01041, 0.0),
    4: (93.0315, -0.0833, 0.30018, -0.6564, 0.78727, -0.5697, 0.2292, -0.0392, 0.0),
    5: (-11.518, -0.2115, 0.48742, -0.8074, 0.95087, -0.7204, 0.32387, -0.0644, 0.0),
    6: (-4.4222, -0.0999, 0.19853, -0.0999, -0.0975, 0.27732, -0.2246, 0.0743, 0.0),
    7: (0.0, -0.0315, -0.1501, 0.44969, -1.0958, 1.44445, -1.0093, 0.2957, 0.0),
    8: (0.0, -0.1532, -0.084, 0.36754, -0.5986, 0.47504, -0.1986, 0.03659, 0.0),
    9: (-76.367, -0.2472, -0.1038, 0.53081, -0.6528, 0.42248, -0.1503, 0.02265, 0.0),
    10: (0.0, -0.1927, -0.1015, 0.31685, -0.3163, 0.19124, -0.0703, 0.01153, 0.0),
    11: (0.0, 0.02452, -0.0539, -0.0674, 0.10823, -0.0625, 0.01679, -0.0017, 0.0),
    12: (-1.5099, 0.20226, -0.1451, 0.00041, 0.04309, -0.0194, 0.00346, -0.0002, 0.0),
    13: (-6.0002, 0.00897, -0.1914, 0.15961, -0.0593, 0.01227, -0.0015, 9.7e-05, -3e-06),
    14: (-0.8696, -0.1901, 0.07654, -0.0229, 0.00487, -0.0008, 8.7e-05, -6e-06, 2.5e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.804711, 0.576863, 1.544),  # 1
    (5.010949, 0.040641, None),
    (4.809505, 0.35454, 1.544),
    (14.18784, 0.03, None),
    (3.659167, 0.2, 1.661),  # 5
    (2.148667, 0.424854, None),
    (21.5791, 0.365358, 1.544),
    (9.699008, 0.061882, None),
    (6.23061, 0.282527, 1.639),
    (8.496966, 0.34789, None),  # 10
    (10.18469, 0.58471, 1.544),
    (-1.51715, 0.356227, None),
    (-2.7118, 0.3, 1.544),
    (2.063638, 0.164562, None),
    (0.0, 0.21, 1.518),  # 15
    (0.0, 0.639942, None),  # 16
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
