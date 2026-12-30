"""Miniature camera lens, 7 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.5383, 0.0108, 0.0209, -0.0477, 0.0729, -0.06, 0.0243, -0.0027, -0.0007, 0.0),
    2: (5.8135, -0.0459, 0.0189, 0.0248, -0.0559, 0.0486, -0.026, 0.0094, -0.0019, 0.0),
    3: (-10.011, -0.085, 0.066, 0.02, -0.0808, 0.0756, -0.0332, 0.0069, -0.0006, 0.0),
    4: (-0.1875, -0.0544, 0.0068, 0.26, -0.6655, 0.9329, -0.7519, 0.3313, -0.061, 0.0),
    5: (0.0, -0.0569, 0.0063, -0.0275, -0.0046, 0.0401, -0.0485, 0.0264, -0.0053, 0.0),
    6: (0.0, -0.0775, -0.0976, 0.271, -0.5329, 0.5567, -0.3323, 0.1128, -0.0176, 0.0),
    7: (47.015, -0.0863, -0.1024, 0.2298, -0.2721, 0.1091, 0.0392, -0.0378, 0.0065, 0.0),
    8: (-99.0, -0.0603, -0.0348, 0.057, -0.0468, 0.0241, -0.007, 0.001, -6e-05, 0.0),
    9: (-99.0, -0.2672, 0.6153, -0.9745, 0.9138, -0.5236, 0.1786, -0.0332, 0.0026, 0.0),
    10: (-0.0701, 0.0268, -0.0377, -0.0253, 0.035, -0.0133, 0.0024, -0.0002, 7e-06, 0.0),
    11: (-97.721, 0.1556, -0.2109, 0.1424, -0.0678, 0.02, -0.0033, 0.0003, -1e-05, 0.0),
    12: (-1.5998, 0.2298, -0.1811, 0.0905, -0.0342, 0.0088, -0.0014, 0.0001, -4e-06, 0.0),
    13: (4.8341, -0.1142, -0.0024, 0.0306, -0.013, 0.0027, -0.0003, 2e-05, -5e-07, 0.0),
    14: (-1.0993, -0.2618, 0.1449, -0.0599, 0.0171, -0.0032, 0.0004, -3e-05, 1e-06, -2e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.777275, 0.623828, 1.5441),  # 1
    (6.456568, 0.1, None),
    (4.41033, 0.236253, 1.6612),
    (2.658351, 0.413785, None),
    (6.587882, 0.464049, 1.5441),  # 5
    (10.52328, 0.17773, None),
    (13.47488, 0.362661, 1.5441),
    (-20.23, 0.232536, None),
    (-3.18309, 0.2, 1.6612),
    (-4.21505, 0.1, None),  # 10
    (6.764633, 0.608917, 1.5441),
    (-2.87919, 0.421093, None),
    (-6.99582, 0.32, 1.5441),
    (1.69, 0.14847, None),
    (0.0, 0.11, 1.5183),  # 15
    (0.0, 0.680678, None),  # 16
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
