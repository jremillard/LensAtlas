"""Miniature camera lens, 6 elements, 2.848 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (-3.1046985, 0.013327566, -0.016199586, 0.25857991, -0.47483609, 0.20945147, 0.53273448, -0.95433722, 0.43048785),
    2: (-2.700327, 0.00025621046, 0.12186468, 0.34225244, -0.52389931, -2.6942337, 12.111551, -18.418539, 10.612886),
    4: (-15.83864, -0.023845152, 0.25146253, -0.65405076, 1.0449393, -0.427838, -1.6620553, 2.2922988, -1.041278),
    5: (1.4789413, 0.0060356981, -0.21442925, -0.040040891, 0.14500629, -0.17672528, -0.78149031, 1.5861007, -1.0803048),
    6: (-8.1380447, -0.054597508, -0.98739035, 0.88426112, -1.2713327, 0.64920906, 3.9181128, -5.9397123, 2.6216086),
    7: (42.254146, -0.02153607, -1.1558674, 1.9760595, -1.40655, 0.54232231, -0.18547191, 0.2221946, -0.14079301),
    8: (25.958748, -0.091482718, -0.13889718, -0.47733001, 3.1445047, -3.9735215, 0.9481097, 1.1331768, -0.55915608),
    9: (-34.442353, -0.21977724, 0.12286109, -0.92756017, 1.8749674, -0.84467615, -0.32372165, -0.037500403, 0.20004461),
    10: (-26.519331, -0.14132436, -0.11315821, -0.037769555, 0.2665578, -0.0048855664, -0.13456931, -0.051790169, 0.059115918),
    11: (-6.6947146, -0.49300821, 0.81013415, -0.71777867, 0.15195774, 0.14615265, -0.010746826, -0.042878549, 0.0089008743),
    12: (-3.162982, -0.48749591, 0.17238351, -0.098692367, 0.23013057, -0.17521466, 0.061152159, -0.010765294, 0.00081415369),
    13: (-3.3340356, 0.052298086, -0.46578859, 0.46367271, -0.16429131, -0.016237276, 0.029525158, -0.0081718577, 0.00075370487),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.02783, 0.275, 1.54492),  # 1
    (1.89038, 0.141, None),
    (0.0, 0.095, None),
    (2.77972, 0.453, 1.54492),
    (-2.39615, 0.409, None),  # 5
    (-1.43864, 0.275, 1.63351),
    (58.41343, 0.07, None),
    (-7.72276, 0.427, 1.54492),
    (-3.92244, 0.07, None),
    (4.38563, 0.71, 1.54492),  # 10
    (-1.36314, 0.07, None),
    (1.16982, 0.4, 1.53385),
    (0.60227, 0.6, None),
    (0.0, 0.25, 1.51633),
    (0.0, 0.41916, None),  # 15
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[12:-1])
print(json.dumps(out))
