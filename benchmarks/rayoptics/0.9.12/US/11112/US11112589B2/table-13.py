"""Miniature camera lens, 4 elements, 2.79 mm, f/1.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.3025, 0.015643, -0.066412, 0.34933, -1.8155, 4.6126, -6.1251, 2.9083),
    2: (38.3358, -0.022144, -1.0903, 8.58, -40.149, 100.45, -131.13, 69.759),
    4: (30.0204, -0.28882, -2.0277, 14.982, -71.774, 190.34, -263.42, 149.05),
    5: (99.0, -0.18329, -0.34262, 3.1534, -12.086, 23.569, -25.933, 12.223),
    6: (-0.687, 0.3832, 0.11536, -2.0929, 9.2979, -20.23, 19.235, -6.4185),
    7: (-4.6948, -0.8631, 2.275, -4.4435, 5.6282, -4.3352, 1.9913, -0.42489),
    8: (-0.7539, -0.20947, 0.14998, -0.14562, 0.10252, -0.041373, 0.008591, -0.0007124),
    9: (-9.9964, -0.089843, 0.052557, -0.040914, 0.019341, -0.0048819, 0.00054653, -1.7023e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.4382, 0.4401, 1.53),  # 1
    (5.3057, 0.0491, None),
    (0.0, 0.5069, None),
    (-4.6833, 0.235, 1.53),
    (-21.3314, 0.2026, None),  # 5
    (-0.9023, 0.4426, 1.62),
    (-0.7002, 0.035, None),
    (1.8453, 0.5176, 1.62),
    (1.1145, 0.5568, None),
    (0.0, 0.21, 1.52),  # 10
    (0.0, 0.775, None),  # 11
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
