"""Lithography lens with a concave mirror, 248 nm, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 248.4  # nm
STOP = 38
EPD = 1.0  # no value depends on it
DISTANCE = 61.584337  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.15668e-07, -1.2208e-12, 1.11312e-16, -8.63596e-21),
    40: (0.0, -5.68027e-08, -1.20518e-12, -5.59783e-17, -8.42298e-22),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (226.39961, 10.935, 1.50839),  # 1
    (133.58099, 75.542159, None),
    (1169.30409, 30.0, 1.50839),
    (-551.8922, 0.081, None),
    (361.25428, 30.0, 1.50839),  # 5
    (-5943.81418, 0.1, None),
    (225.16771, 30.0, 1.50839),
    (682.33656, 61.389241, None),
    (-507.86321, 11.8098, 1.50839),
    (183.65506, 185.393182, None),  # 10
    (301.09677, 40.0, 1.50839),
    (-378.84696, 203.117577, None),
    (-110.24174, 12.0, 1.50839),
    (-747.82409, 20.0, None),
    (-267.3511, -20.0, "mirror"),  # 15
    (-747.82409, -12.0, 1.50839),
    (-110.24174, -203.117577, None),
    (-378.84696, -40.0, 1.50839),
    (301.09677, -185.393182, None),
    (183.65506, -11.8098, 1.50839),  # 20
    (-507.86321, -61.389241, None),
    (682.33556, -30.0, 1.50839),
    (225.16771, -0.1, None),
    (-5943.81418, -30.0, 1.50839),
    (361.25428, -0.081, None),  # 25
    (-551.8922, -30.0, 1.50839),
    (1169.30409, -2.0, None),
    (0.0, 0.0, 1.50839),
    (0.0, 75.0, "mirror"),
    (0.0, 100.0, None),  # 30
    (0.0, 75.0, 1.50839),
    (0.0, -20.0, "mirror"),
    (0.0, -315.366289, None),
    (-231.46059, -30.0, 1.50839),
    (1966.65571, -84.633711, None),  # 35
    (0.0, -7.0, 1.50839),
    (0.0, -5.0, None),
    (0.0, -5.0, None),
    (-139.80277, -25.0, 1.50839),
    (-262.46968, -80.730669, None),  # 40
    (-109.21668, -35.0, 1.50839),
    (1305.58094, -0.1, None),
    (-105.8446, -15.0, 1.50839),
    (-80.65665, -3.0, None),
    (-100.2121, -58.387047, 1.50839),  # 45
    (772.99694, -15.0, None),  # 46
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
