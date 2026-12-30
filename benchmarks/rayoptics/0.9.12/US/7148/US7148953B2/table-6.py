"""Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.18, table 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 404.7  # nm
STOP = 9
EPD = 1.0  # no value depends on it
DISTANCE = 7.8384  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 4.53792e-11, -1.91471e-15, 1.37211e-19, -2.85379e-24),
    10: (0.0, 4.53792e-11, -1.91471e-15, 1.37211e-19, -2.85379e-24),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 80.0, 1.619842),  # 1
    (0.0, 0.0, None),
    (0.0, 88.7335, 1.469613),
    (-149.388, 0.0, None),
    (-149.388, 67.01, 1.590643),  # 5
    (-187.024, 0.0, None),
    (-187.024, 96.0, 1.550548),
    (-325.747, 860.4965, None),
    (-1201.595, -860.4965, "mirror"),
    (-325.747, -96.0, 1.550548),  # 10
    (-187.024, 0.0, None),
    (-187.024, -67.01, 1.590643),
    (-149.388, 0.0, None),
    (-149.388, -88.7335, 1.469613),
    (0.0, 0.0, None),  # 15
    (0.0, -80.0, 1.619842),
    (0.0, -7.8384, None),  # 17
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
