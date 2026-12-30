"""Miniature camera lens, 6 elements, 6.12 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.091, -0.0029087, -0.0020688, 0.0088584, -0.024016, 0.032212, -0.024094, 0.01018, -0.002246, 0.00019905),
    3: (100.0, 0.024747, -0.0028414, -0.077278, 0.19464, -0.22635, 0.14838, -0.055807, 0.011177, -0.00092169),
    4: (-137.5802, -0.0012248, 0.022551, -0.16669, 0.42676, -0.54662, 0.40143, -0.17142, 0.039485, -0.0037897),
    5: (0.0, -0.019833, 0.051692, -0.18888, 0.47644, -0.65938, 0.53821, -0.25857, 0.067461, -0.0073578),
    6: (31.4689, -0.010809, -0.013721, 0.13989, -0.32508, 0.4715, -0.42876, 0.2374, -0.073132, 0.096169),
    7: (0.0, -0.071208, 0.054319, -0.094906, 0.2157, -0.31269, 0.2598, -0.11867, 0.023846, -0.0005974),
    8: (0.0, -0.18671, -0.047085, 0.16715, -0.38328, 0.53299, -0.3909, 0.085814, 0.043483, -0.018387),
    9: (0.0, -0.16111, 0.036584, -0.031228, 0.080878, -0.074051, 0.036326, -0.014657, 0.0072265, -0.0017279),
    10: (0.0, -0.38636, 0.34157, 0.16165, -2.0863, 4.9103, -6.1981, 4.5338, -1.5474, -0.33768),
    11: (-1.0, -0.41993, 0.61245, -0.7204, 0.45021, 0.062839, -0.40832, 0.41447, -0.24391, 0.095301),
    12: (0.0, -0.10646, 0.11606, 0.012272, -0.16599, 0.20754, -0.14675, 0.069409, -0.023131, 0.0055162),
    13: (0.0, -0.11571, 0.12029, -0.13345, 0.14224, -0.11458, 0.06493, -0.025943, 0.0073845, -0.0015015),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.1, None),  # 1
    (1.949, 0.8907, 1.55),
    (-17.5716, 0.1, None),
    (33.0756, 0.2531, 1.68),
    (4.9187, 0.6089, None),  # 5
    (9.4493, 0.6102, 1.54),
    (3.9755, 0.3189, None),
    (5.1142, 0.2929, 1.67),
    (5.7298, 0.7122, None),
    (5.4922, 0.4073, 1.54),  # 10
    (1.9817, 0.4255, None),
    (51.2933, 0.7845, 1.68),
    (-84.7835, 0.1098, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.26, None),  # 15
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
