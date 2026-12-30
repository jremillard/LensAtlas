"""Lithography lens for 248 nm, NA 0.6, embodiment 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.4  # nm
STOP = 27
EPD = 1.0  # no value depends on it
DISTANCE = 100.0  # of the object

ASPHERES = {  # surface: K, A6, A8, A10
    17: (-2.661869, -2.55048e-12, 1.47406e-16, -1.18805e-21),
    20: (-0.54908, -1.15666e-11, -1.24625e-15, -3.55418e-20),
    23: (-0.224114, -1.00718e-12, -5.71948e-17, -7.99517e-21),
    32: (-0.265654, 2.33923e-13, -8.2188e-18, -7.83936e-22),
    35: (5.748911, -9.64512e-12, -1.44424e-17, -8.30129e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 31.064832, 1.508379),  # 1
    (-319.19804, 0.5, None),
    (372.77743, 21.522479, 1.508379),
    (-527.12987, 0.533269, None),
    (257.97242, 25.026431, 1.508379),  # 5
    (-458.07687, 0.5, None),
    (192.89255, 29.600874, 1.508379),
    (94.04524, 20.189604, None),
    (-203.47606, 12.5, 1.508379),
    (101.26386, 25.350411, None),  # 10
    (-88.69592, 12.5, 1.508379),
    (477.36249, 38.837673, None),
    (-388.59866, 29.772526, 1.508379),
    (-128.56968, 0.5, None),
    (0.0, 34.828818, 1.508379),  # 15
    (-169.79089, 0.5, None),
    (164.20812, 37.451141, 1.508379),
    (-580.70477, 0.534351, None),
    (154.44848, 43.662169, 1.508379),
    (65.57053, 38.696552, None),  # 20
    (-202.76784, 12.5, 1.508379),
    (177.36456, 29.169335, None),
    (-113.08003, 44.958063, 1.508379),
    (-174.96085, 1.384213, None),
    (0.0, 31.688913, 1.508379),  # 25
    (-190.86857, 15.033183, None),
    (0.0, 17.88836, None),
    (323.24389, 42.918832, 1.508379),
    (-944.48687, 62.962549, None),
    (198.47214, 29.62382, 1.508379),  # 30
    (1011.70055, 1.355644, None),
    (176.37025, 31.055074, 1.508379),
    (581.83982, 42.219436, None),
    (85.86514, 44.511162, 1.508379),
    (177.65131, 45.659429, None),  # 35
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
                coefs=[0.0, 0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
print(json.dumps(out))
