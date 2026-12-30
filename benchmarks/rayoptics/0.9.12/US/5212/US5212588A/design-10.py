"""Two-mirror lithography system for 10 nm, 3.3 times smaller, NA 0.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it
DISTANCE = 2112.078151  # of the object

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-1.0795301941, -4.4951395e-11, -5.7691058e-17, -2.2368228e-23),
    2: (-0.122809, -4.39687e-12, -4.54033e-18, -3.07562e-24),
    3: (-1.0795301941, -4.4951395e-11, -5.7691058e-17, -2.2368228e-23),
    4: (-0.122809, -4.39687e-12, -4.54033e-18, -3.07562e-24),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1777.13023, -913.459893, "mirror"),  # 1
    (1779.28237, 913.459893, "mirror"),
    (1777.13023, -913.459893, "mirror"),
    (1779.28237, 1116.602503, "mirror"),  # 4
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
# The patent leaves out the minus sign.
out["magnification"] = abs(magnification(lens))
out["bf"] = None  # this program cannot calculate it
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
