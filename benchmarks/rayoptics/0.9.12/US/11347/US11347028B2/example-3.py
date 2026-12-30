"""Miniature camera lens, 6 elements, 3.719 mm, f/1.683. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (-0.41, -0.002, 0.047, -0.093, 0.093, -0.056, 0.008, 0.009, -0.007),
    2: (0.996, 0.001, -0.044, 0.057, 0.013, -0.089, 0.016, 0.045, -0.021),
    3: (0.202, -0.023, 0.0, 0.05, 0.022, -0.05, -0.026, 0.05, -0.013),
    4: (-0.694, 0.0, -0.014, 0.062, 0.062, -0.036, -0.062, -0.062, 0.185),
    5: (-0.995, -0.013, -0.171, 0.204, -0.208, 0.052, 0.053, 0.053, 0.031),
    6: (1.0, -0.002, 0.145, -1.638, 5.718, -11.903, 14.581, -9.667, 2.707),
    7: (0.453, -0.021, -0.006, 0.0, -0.05, 0.016, -0.048, 0.046, -0.011),
    8: (-0.291, 0.052, -0.421, 0.666, -0.531, 0.159, 0.042, -0.037, 0.006),
    9: (41.061, 0.393, -0.954, 1.1, -0.88, 0.413, -0.085, 0.0, 0.002),
    10: (-49.945, 0.088, -0.069, -0.092, 0.132, -0.081, 0.029, -0.006, 0.0),
    11: (-2.001, -0.496, 0.45, -0.308, 0.15, -0.044, 0.008, -0.001, 0.0),
    12: (-0.832, -0.397, 0.271, -0.162, 0.07, -0.019, 0.003, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5129, 0.6857, 1.546),  # 1
    (32.1803, 0.0277, None),
    (5.763, 0.25, 1.667),
    (2.3179, 0.3066, None),
    (9.0802, 0.338, 1.546),  # 5
    (231.4954, 0.2541, None),
    (-45.5701, 0.27, 1.644),
    (20.3492, 0.1881, None),
    (-427.3125, 0.4901, 1.644),
    (16.1114, 0.025, None),  # 10
    (1.4156, 0.6237, 1.536),
    (1.2832, 0.1911, None),
    (0.0, 0.21, 1.518),
    (0.0, 0.62, None),  # 14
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
