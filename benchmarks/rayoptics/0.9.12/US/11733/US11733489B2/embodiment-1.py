"""Infrared lens with one glass and four plastic lenses, 5 elements, 3.03 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (2.7104, 0.0038389, -0.00046257, 3.4013e-05, -1.9104e-06, 6.5708e-08, -1.1351e-09, 5.6384e-12),
    2: (0.26145, -0.040575, 0.35028, -1.1237, 1.384, -1.0441, 0.41759, -0.056927),
    4: (2.4609, -0.004862, -0.014106, 0.015167, -0.011249, 0.0040195, -0.00059561, -1.3421e-06),
    5: (-0.2743, 0.036062, -0.024537, 0.01007, -0.002805, 0.00034475, 1.1437e-05, -5.7186e-06),
    6: (95.151, -0.01023, -0.0038757, 0.0037599, -0.001918, 0.00058016, -9.1556e-05, 5.2247e-06),
    7: (-4.4062, -0.032282, 0.0194, -0.0058483, 0.00079259, 0.00021559, -8.8885e-05, 8.0457e-06),
    10: (55.55, -0.032934, 0.0050953, -0.0001316, 6.4294e-05, -1.4588e-06, -3.3103e-06, 3.2974e-07),
    11: (26.471, -0.02355, 0.0053714, -0.0003315, -4.1645e-05, 2.4127e-05, -4.4268e-06, 2.4438e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (12.636, 1.905, 1.5274),  # 1
    (1.933, 4.067, None),
    (0.0, -0.124, None),
    (4.562, 2.07, 1.5274),
    (-2.504, 0.132, None),  # 5
    (23.115, 0.669, 1.622),
    (3.0, 0.5, None),
    (11.99, 1.764, 1.7183),
    (-4.153, 0.069, None),
    (-17.552, 0.614, 1.622),  # 10
    (17.696, 0.7, None),
    (0.0, 0.7, 1.51),
    (0.0, 2.44, None),  # 13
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
