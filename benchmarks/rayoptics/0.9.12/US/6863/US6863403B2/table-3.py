"""Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.435, 193.3 nm, table 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.3  # nm
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 4.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 2.58962e-11, 1.98197e-16, 8.56012e-22, 1.50805e-26),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 34.0, 1.560289),  # 1
    (0.0, 0.0, None),
    (0.0, 43.9936, 1.560289),
    (-137.305, 4.3078, None),
    (-116.108, 77.8, 1.560289),  # 5
    (-161.314, 1.5, None),
    (-481.652, 38.0, 1.560289),
    (-395.742, 1.5002, None),
    (-1012.08, 38.0, 1.560289),
    (-1266.111, 306.8983, None),  # 10
    (-544.016, -306.8983, "mirror"),
    (-1266.111, -38.0, 1.560289),
    (-1012.08, -1.5002, None),
    (-395.742, -38.0, 1.560289),
    (-481.652, -1.5, None),  # 15
    (-161.314, -77.8, 1.560289),
    (-116.108, -4.3078, None),
    (-137.305, -43.9936, 1.560289),
    (0.0, 0.0, None),
    (0.0, -34.0, 1.560289),  # 20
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
