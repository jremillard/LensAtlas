"""Four-mirror projection system for extreme ultraviolet light, NA 0.1, 1/4x, stop at mirror M3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it
DISTANCE = 1217.6324  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -5.8979e-11, -7.6601e-16, 2.2465e-20, -3.0192e-25),
    2: (-1.157332, 0.0, -1.3838e-16, 2.6899e-21, -5.5472e-26),
    4: (0.116, 0.0, 2.69e-16, -1.7417e-20, 6.5082e-25),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7209.8, -687.87712, "mirror"),  # 1
    (1254.0, 511.9303, "mirror"),
    (396.47273, -266.70187, "mirror"),
    (536.32695, 493.652606, "mirror"),  # 4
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
