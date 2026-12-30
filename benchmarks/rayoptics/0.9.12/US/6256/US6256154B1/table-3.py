"""Solid immersion mirror lens for optical discs, NA 1.5, with a small lens in front. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 650.0  # nm
STOP = 1  # not given in the patent
EPD = 0.021  # no value depends on it
DISTANCE = 2.44882  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.119192, 0.000163133, 2.75907e-05, 1.47e-06, 1.27e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 4.0, 1.51452),  # 1
    (0.0, 0.2, None),
    (152.93265, 0.2, 1.77666),
    (-4.30933, 0.35, None),
    (-0.67, 1.1842, 1.8007),  # 5
    (0.0, -1.5158, "mirror"),
    (2.5308, 1.5158, "mirror"),
    (0.0, 0.0003, 1.5612),
    (0.0, 0.29367, 1.8007),  # 9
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
out["f_glass"] = None  # this program cannot calculate it
out["track"] = None  # this program cannot calculate it
out["na"] = None  # this program cannot calculate it
print(json.dumps(out))
