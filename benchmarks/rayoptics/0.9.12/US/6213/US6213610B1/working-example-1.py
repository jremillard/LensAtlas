"""Four-mirror projection system for extreme ultraviolet light, NA 0.1, 1/4x, ring radius 30 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it
DISTANCE = 430.079395  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -8.80464e-10, 5.71681e-15, -6.49958e-20, 4.58803e-25),
    3: (0.0, -4.70138e-11, -8.17504e-17, -2.03736e-23, -6.78385e-28),
    5: (0.0, 8.32308e-09, 1.03672e-13, -1.7593e-17, 7.00374e-21),
    6: (0.0, 1.62223e-11, 6.92754e-17, -6.22518e-22, 1.93427e-26),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 328.252083, None),  # 1
    (0.0, -567.459189, "mirror"),
    (1042.96191, 871.304731, "mirror"),
    (0.0, 293.356081, None),
    (409.29671, -547.201623, "mirror"),  # 5
    (655.87223, 642.640534, "mirror"),  # 6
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
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
