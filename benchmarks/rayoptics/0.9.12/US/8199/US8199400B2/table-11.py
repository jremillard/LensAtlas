"""Immersion lithography system with 2 mirrors in line, 4:1, NA 1.2, sixth example. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.0  # nm
STOP = 37
EPD = 1.0  # no value depends on it
DISTANCE = 35.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    2: (0.0, 1.643437e-09, 1.208889e-14, 8.824285e-18, 2.922597e-21, -2.369521e-25, 3.356358e-30, 2.828477e-35, 1.43086e-38),
    10: (0.0, 8.928205e-09, 1.236176e-11, -1.197673e-15, 6.507491e-19, -1.334779e-22, 2.670393e-26, -3.381376e-30, 2.797022e-34),
    11: (0.0, -8.734171e-08, 2.818326e-12, -1.228572e-15, 1.04226e-18, -3.756091e-23, -1.47357e-25, 7.050051e-29, -9.591943e-33),
    21: (-0.496553, 0.0, 5.747313e-15, -1.412426e-19, 2.261574e-23, -1.450149e-27, 5.77235e-32, -1.232729e-36, 1.12021e-41),
    22: (-0.336642, 0.0, -6.240079e-15, 6.784381e-20, -7.158782e-23, 8.093083e-27, -5.720179e-31, 2.078917e-35, -3.14552e-40),
    26: (0.0, -7.826978e-08, 1.072045e-12, 4.523977e-16, -1.271459e-19, 3.954232e-23, -1.083373e-26, 1.465752e-30, -8.52065e-35),
    30: (0.0, 1.171952e-07, 5.982055e-12, -1.760506e-16, -1.993128e-20, -9.529811e-24, 1.085578e-28, 2.273221e-31, -2.669719e-35),
    31: (0.0, -8.372229e-08, 1.174253e-12, -2.681026e-16, -1.550679e-20, -1.593859e-24, -3.657276e-30, 2.631779e-32, -7.142431e-36),
    38: (0.0, -4.940289e-08, 4.933796e-13, 6.928288e-17, -1.609487e-21, -7.739698e-26, 2.774226e-30, -1.572253e-36, -4.163468e-40),
    41: (0.0, -1.537092e-08, 3.778447e-12, -2.017127e-16, 1.881073e-20, -2.087789e-24, 1.840295e-28, -9.812256e-33, 2.332003e-37),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (213.125261, 21.214076, 1.560786),  # 1
    (480.525665, 1.0, None),
    (185.297502, 31.99361, 1.560786),
    (7598.261113, 4.99931, None),
    (117.345388, 11.527031, 1.560786),  # 5
    (90.286435, 62.598487, None),
    (309.86109, 34.537793, 1.560786),
    (-255.169966, 1.000267, None),
    (183.493169, 25.255034, 1.560786),
    (-733.608935, 19.93261, None),  # 10
    (331.584148, 52.054611, 1.560786),
    (-141.351439, 8.662425, None),
    (-135.694467, 12.0, 1.560786),
    (-438.411699, 16.902875, None),
    (-80.203122, 31.804553, 1.560786),  # 15
    (-123.130978, 34.20875, None),
    (-308.56194, 19.408823, 1.560786),
    (-190.486221, 1.000288, None),
    (-339.277899, 24.240054, 1.560786),
    (-169.353619, 266.539075, None),  # 20
    (-190.594737, -226.539075, "mirror"),
    (178.620508, 266.539075, "mirror"),
    (221.347957, 30.251017, 1.560786),
    (1463.195317, 1.0, None),
    (250.202612, 40.863033, 1.560786),  # 25
    (143.175358, 28.10582, None),
    (-407.324144, 12.000273, 1.560786),
    (115.532167, 36.89744, None),
    (-221.836172, 11.999999, 1.560786),
    (-226.960357, 1.0, None),  # 30
    (2492.69791, 55.157108, 1.560786),
    (-161.739806, 1.0, None),
    (-695.448789, 45.255799, 1.560786),
    (-259.466566, 1.0, None),
    (1602.78268, 56.9581, 1.560786),  # 35
    (-470.968577, 1.0, None),
    (0.0, 0.0, None),
    (386.901024, 44.983112, 1.560786),
    (-272.274704, 1.0, None),
    (175.872135, 43.089438, 1.560786),  # 40
    (-2548.763499, 1.0, None),
    (91.643707, 37.595346, 1.560786),
    (255.781458, 1.0, None),
    (67.785174, 39.963844, 1.560786),
    (0.0, 3.0, 1.436677),  # 45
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
