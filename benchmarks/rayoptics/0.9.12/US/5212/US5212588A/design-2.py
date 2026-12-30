"""Two-mirror lithography system for 13 nm, 3.3 times smaller, NA 0.11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it
DISTANCE = 2112.461005  # of the object

ASPHERES = {  # surface: K, A4, A6
    1: (-1.0785118254, -4.4869423e-11, -5.9169516e-17),
    2: (-0.1132930552, -4.5937664e-12, -4.8625754e-18),
    3: (-1.0785118254, -4.4869423e-11, -5.9169516e-17),
    4: (-0.1132930552, -4.5937664e-12, -4.8625754e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1777.59247, -913.336954, "mirror"),  # 1
    (1779.26508, 913.336954, "mirror"),
    (1777.59247, -913.336954, "mirror"),
    (1779.26508, 1116.382811, "mirror"),  # 4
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
