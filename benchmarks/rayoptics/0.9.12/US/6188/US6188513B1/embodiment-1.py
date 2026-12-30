"""Lithography system of six mirrors, 13.4 nm, NA 0.25, embodiment 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 1.0  # no value depends on it
DISTANCE = 571.360799  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 2.57792e-10, 3.3782e-15, 1.92267e-20, 1.3845e-23, -1.30398e-27),
    2: (0.0, -1.2058e-10, -3.48526e-15, -7.27992e-20, -1.09166e-24, 1.02773e-29),
    3: (0.0, -2.52549e-12, 4.59863e-14, -4.08832e-18, 7.35791e-22, -6.10556e-26),
    4: (0.0, -2.54088e-11, 1.074e-16, -3.68172e-21, 4.78919e-26, -2.69303e-31),
    5: (0.0, 7.80133e-09, 3.4276e-14, -2.19165e-18, -3.56267e-22, 3.27541e-26),
    6: (0.0, 1.66825e-10, 1.26597e-15, 8.21011e-21, 1.09536e-25, -7.00172e-31),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2075.00938, -388.171957, "mirror"),  # 1
    (675.69513, 388.271957, "mirror"),
    (285.88109, -353.558017, "mirror"),
    (635.18525, 933.029984, "mirror"),
    (851.89756, -365.631792, "mirror"),  # 5
    (466.29182, 395.631792, "mirror"),  # 6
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
