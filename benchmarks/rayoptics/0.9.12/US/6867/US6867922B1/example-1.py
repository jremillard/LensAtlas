"""Lithography lens for 193 nm, NA 0.65, 4 times smaller, example 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.0  # nm
STOP = 22
EPD = 1.0  # no value depends on it
DISTANCE = 70.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    10: (-0.07924169, -3.355354e-08, -8.165025e-12, -1.282327e-15, -3.015911e-19, 1.508201e-23, -1.215145e-26),
    12: (0.0, -2.702105e-08, 8.731564e-12, 1.171736e-15, 5.51459e-19, -1.037663e-22, 3.178927e-26),
    20: (-0.1689089, 2.282695e-08, 2.768267e-13, 4.557746e-19, -7.785683e-23, 6.124503e-28, 3.667262e-32),
    23: (0.001549976, -3.48819e-09, -5.892913e-13, 6.390236e-18, -3.718856e-22, 8.770095e-27, -1.683943e-31),
    25: (-0.07080562, -2.442717e-08, 1.674842e-13, -5.964801e-18, 1.311802e-22, -1.028257e-26, 1.440202e-32),
    33: (-0.6457308, 5.11413e-08, 1.559426e-11, -1.398483e-15, 5.6071e-19, -1.18128e-22, 1.258543e-26),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7563.434, 11.0, 1.5014),  # 1
    (251.917, 17.2, None),
    (-2311.851, 38.351, 1.5602),
    (-271.421, 7.945, None),
    (334.3, 33.453, 1.5602),  # 5
    (-219.013, 1.0, None),
    (173.82, 17.822, 1.5602),
    (472.228, 1.0, None),
    (166.425, 20.537, 1.5014),
    (92.001, 26.942, None),  # 10
    (-492.808, 47.0, 1.5602),
    (539.947, 53.772, None),
    (-87.519, 11.0, 1.5602),
    (183.967, 23.005, None),
    (-92.489, 11.0, 1.5602),  # 15
    (-1991.709, 38.78, None),
    (5589.217, 33.16, 1.5602),
    (-210.728, 1.0, None),
    (19670.824, 26.317, 1.5014),
    (-278.596, 1.0, None),  # 20
    (459.32, 42.261, 1.5014),
    (-419.941, 199.293, None),
    (262.924, 28.089, 1.5014),
    (1496.662, 37.244, None),
    (202.338, 31.685, 1.5014),  # 25
    (1192.437, 1.0, None),
    (194.38, 27.82, 1.5014),
    (605.386, 6.888, None),
    (170.01, 29.602, 1.5602),
    (243.002, 8.981, None),  # 30
    (196.503, 18.733, 1.5602),
    (141.592, 27.827, None),
    (205.568, 13.49, 1.5602),
    (405.138, 35.803, None),  # 34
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
