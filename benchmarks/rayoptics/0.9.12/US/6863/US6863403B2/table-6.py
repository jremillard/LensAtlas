"""Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.435, 157.631 nm, table 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.631  # nm
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 4.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 1.96149e-11, 1.55956e-16, 8.12495e-22, 1.21311e-26),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 34.0, 1.559262),  # 1
    (0.0, 0.0, None),
    (0.0, 47.5563, 1.559262),
    (-140.686, 4.4547, None),
    (-117.667, 77.8, 1.559262),  # 5
    (-162.562, 1.5, None),
    (-528.689, 38.0, 1.559262),
    (-401.134, 1.5, None),
    (-1563.422, 38.0, 1.559262),
    (-2463.529, 303.189, None),  # 10
    (-544.406, -303.189, "mirror"),
    (-2463.529, -38.0, 1.559262),
    (-1563.422, -1.5, None),
    (-401.134, -38.0, 1.559262),
    (-528.689, -1.5, None),  # 15
    (-162.562, -77.8, 1.559262),
    (-117.667, -4.4547, None),
    (-140.686, -47.5563, 1.559262),
    (0.0, 0.0, None),
    (0.0, -34.0, 1.559262),  # 20
    (0.0, -4.0, None),  # 21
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
print(json.dumps(out))
