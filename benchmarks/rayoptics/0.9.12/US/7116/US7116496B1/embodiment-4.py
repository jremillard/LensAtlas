"""Lithography lens for 1:1 copies, Wynne-Dyson type, NA 0.34, table 4. RayOptics 0.9.12.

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
    4: (0.0, 6.07322e-09, -7.74626e-13, 1.55889e-17, -2.0435e-22, 4.46719e-26),
    5: (0.0, 4.82006e-09, -6.70469e-13, 1.29618e-17, -1.68338e-22, 3.68102e-26),
    9: (0.0, -6.97678e-14, 1.76001e-19, 3.69692e-24, -1.21709e-29, 0.0),
    13: (0.0, 4.82006e-09, -6.70469e-13, 1.29618e-17, -1.68338e-22, 3.68102e-26),
    14: (0.0, 6.07322e-09, -7.74626e-13, 1.55889e-17, -2.0435e-22, 4.46719e-26),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 80.0, 1.627429),  # 1
    (0.0, 0.0, None),
    (0.0, 57.0, 1.535742),
    (-167.605, 1.0, None),
    (-166.986, 166.0, 1.619289),  # 5
    (-331.766, 0.0, None),
    (-331.766, 88.0, 1.474541),
    (-376.002, 804.0009, None),
    (-1204.37, -804.0009, "mirror"),
    (-376.002, -88.0, 1.474541),  # 10
    (-331.766, 0.0, None),
    (-331.766, -166.0, 1.619289),
    (-166.986, -1.0, None),
    (-167.605, -57.0, 1.535742),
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
