"""Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.435, 193.3 nm, table 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.3  # nm
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 3.5  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 1.14297e-12, 1.5138e-17, 1.57864e-23, 5.81245e-27),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 34.0, 1.501436),  # 1
    (0.0, 0.0, None),
    (0.0, 43.9936, 1.501436),
    (-138.821, 6.2692, None),
    (-116.466, 77.8, 1.560289),  # 5
    (-158.824, 2.0521, None),
    (-1391.235, 38.0, 1.501436),
    (-457.136, 1.5, None),
    (-2126.796, 38.0, 1.560289),
    (5607.105, 304.8851, None),  # 10
    (-543.641, -304.8851, "mirror"),
    (5607.105, -38.0, 1.560289),
    (-2126.796, -1.5, None),
    (-457.136, -38.0, 1.501436),
    (-1391.235, -2.0521, None),  # 15
    (-158.824, -77.8, 1.560289),
    (-116.466, -6.2692, None),
    (-138.821, -43.9936, 1.501436),
    (0.0, 0.0, None),
    (0.0, -34.0, 1.501436),  # 20
    (0.0, -3.5, None),  # 21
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
