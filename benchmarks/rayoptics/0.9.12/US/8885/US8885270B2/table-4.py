"""Miniature camera lens, 5 elements, 3.68 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.41415, -0.0037689, 0.017668, -0.023233, 0.003342, 0.045468, 0.0),
    2: (50.0, 0.056716, -0.023292, 0.021713, -0.015444, 0.064215, 0.0),
    4: (-11.747, 0.0059161, 0.038159, -0.045582, 0.0024607, 0.017962, 0.0),
    5: (-3.9137, 0.050498, 0.084768, -0.061733, -0.0044361, 0.059071, 0.0),
    6: (8.009, -0.13885, 0.017173, -0.012066, 0.013749, -0.01251, 0.0),
    7: (-14.055, -0.059943, -0.0025211, 0.0048573, -0.0025635, -5.3913e-05, 0.0),
    8: (9443.5, -0.026923, -0.0069462, 0.005588, 0.0020439, -0.0006577, 0.0),
    9: (-2.1964, -0.06871, 0.03903, -0.03438, 0.018717, -0.0029798, 2.3194e-05),
    10: (-26.589, -0.18864, 0.075124, -0.010881, -0.00020196, 0.00021077, -1.5301e-05),
    11: (-4.8047, -0.091556, 0.036408, -0.010524, 0.0019471, -0.00019775, 8.2707e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.551, 0.433, 1.5447),  # 1
    (48.237, 0.048, None),
    (0.0, 0.002, None),
    (2.606, 0.183, 1.632),
    (1.411, 0.792, None),  # 5
    (5.418, 0.325, 1.583),
    (2.92, 0.117, None),
    (-232.117, 0.883, 1.5447),
    (-1.563, 0.552, None),
    (2.244, 0.43, 1.5305),  # 10
    (0.977, 0.5, None),
    (0.0, 0.145, 1.5163),
    (0.0, 0.290622, None),  # 13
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
