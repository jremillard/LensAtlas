"""Projection lens with an image inside, 20 elements, 1 mm, f/1.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 31
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-2.5463783, 0.020188634, 0.0030478107, -0.0016698075, 0.00011542942, 3.2492229e-05, -4.2531025e-06, -4.4240382e-07, 8.2458321e-08, 4.2880382e-09, -1.0095171e-09, -3.92891e-11, 9.1888923e-12, 2.8547071e-13, -6.0738874e-14, -1.0586871e-15, 2.3574437e-16, 1.1161198e-18, -3.6582153e-19),
    2: (-70.382468, 0.031358694, -0.029896469, 0.036772078, -0.029908896, 0.016669831, -0.006627516, 0.0019146829, -0.00040534017, 6.2888677e-05, -7.0778056e-06, 5.6299446e-07, -2.9976192e-08, 9.4894364e-10, -1.2862398e-11, 1.5165433e-14, -4.6702764e-15, -3.1901302e-17, 1.042364e-17),
    19: (-1.42607564, -0.0050945452, 0.01311856, -0.0056112173, -0.0016330754, 0.0024342264, -0.00034232296, -0.00045272672, 0.00015449186, 3.7074546e-05, -2.3378235e-05, -2.0299221e-07, 1.7281377e-06, -1.7564081e-07, -5.9700627e-08, 1.1131941e-08, 5.4474267e-10, -2.1807038e-10, 1.042467e-11),
    20: (-0.4076197, -0.0040495354, 0.012059833, -0.003710238, -0.00064465878, 0.00097058579, -0.00010367408, -0.00014810355, 3.7964877e-05, 1.1398645e-05, -5.1141232e-06, -1.5338201e-07, 3.2746925e-07, -3.3290055e-08, -8.9049879e-09, 1.9880145e-09, 1.7067502e-11, -3.4337789e-11, 2.3614055e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-5.226, 0.74, 1.53158),  # 1
    (-14.483, 1.67, None),
    (10.974, 0.39, 1.83481),
    (5.687, 1.43, None),
    (10.055, 0.3, 1.91082),  # 5
    (4.228, 2.51, None),
    (-15.278, 0.23, 1.72916),
    (7.674, 5.23, None),
    (28.299, 1.24, 1.8061),
    (-13.124, 0.64, None),  # 10
    (12.658, 0.47, 1.84666),
    (19.874, 9.22, None),
    (12.014, 1.72, 1.497),
    (-12.014, 0.25, None),
    (24.861, 2.35, 1.6779),  # 15
    (-4.892, 0.23, 1.80518),
    (4.892, 2.49, 1.497),
    (-12.051, 0.75, None),
    (-7.151, 0.94, 1.51007),
    (-5.35, 4.41, None),  # 20
    (22.906, 1.33, 1.84666),
    (-34.775, 1.72, None),
    (0.0, 15.83, None),
    (-64.712, 0.33, 1.8061),
    (9.242, 3.04, 1.63854),  # 25
    (-12.612, 0.17, None),
    (8.776, 2.05, 1.6968),
    (0.0, 4.79, None),
    (4.673, 0.17, 1.5927),
    (3.403, 1.98, None),  # 30
    (0.0, 1.89, None),
    (-3.034, 0.17, 1.80518),
    (12.611, 1.11, 1.59282),
    (-4.838, 0.03, None),
    (-57.476, 2.24, 1.497),  # 35
    (-4.717, 1.15, None),
    (13.843, 0.96, 1.92286),
    (-27.294, 3.29, None),
    (0.0, 6.78, 1.51633),
    (0.0, 0.0, None),  # 40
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


out = {}
lens = build(ROWS)
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
