"""Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.34, table 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 365.0  # nm
STOP = 9
EPD = 1.0  # no value depends on it
DISTANCE = 4.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, 5.38198e-09, -1.44457e-12, 1.28028e-16, -7.13994e-21, 1.10289e-25),
    5: (0.0, 3.73814e-09, -1.07614e-12, 9.47977e-17, -5.34396e-21, 8.21139e-26),
    9: (0.0, -6.48814e-13, -4.32686e-20, -7.28682e-24, 4.90634e-29, 0.0),
    13: (0.0, 3.73814e-09, -1.07614e-12, 9.47977e-17, -5.34396e-21, 8.21139e-26),
    14: (0.0, 5.38198e-09, -1.44457e-12, 1.28028e-16, -7.13994e-21, 1.10289e-25),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 80.0, 1.627429),  # 1
    (0.0, 0.0, None),
    (0.0, 71.0, 1.474541),
    (-153.095, 1.0, None),
    (-153.074, 116.0, 1.636044),  # 5
    (-264.195, 0.0, None),
    (-264.195, 65.0, 1.474541),
    (-316.63, 863.0012, None),
    (-1202.214, -863.0012, "mirror"),
    (-316.63, -65.0, 1.474541),  # 10
    (-264.195, 0.0, None),
    (-264.195, -116.0, 1.636044),
    (-153.074, -1.0, None),
    (-153.095, -71.0, 1.474541),
    (0.0, 0.0, None),  # 15
    (0.0, -80.0, 1.627429),
    (0.0, -4.0, None),  # 17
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
