"""Four-mirror projection system for extreme ultraviolet light, NA 0.1, 1/4x, ring radius 15 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it
DISTANCE = 421.533199  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -4.69482e-09, 1.28696e-13, -2.00847e-17, 2.96244e-21),
    3: (0.0, -5.51632e-11, -5.34445e-17, -2.09735e-21, 2.17365e-26),
    5: (0.0, 6.27931e-09, -2.85097e-13, 3.82388e-16, -1.87678e-19),
    6: (0.0, 5.73585e-12, 6.68044e-17, 2.50251e-21, -1.6808e-25),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 195.113908, None),  # 1
    (2430.13474, -533.860357, "mirror"),
    (894.29705, 851.779609, "mirror"),
    (0.0, 271.729305, None),
    (449.09562, -553.918512, "mirror"),  # 5
    (651.0556, 626.912313, "mirror"),  # 6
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
