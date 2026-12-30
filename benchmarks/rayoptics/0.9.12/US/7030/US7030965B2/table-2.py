"""Lithography lens for 157 nm with four mirrors, 5 times smaller, NA 0.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.6  # nm
STOP = 31
EPD = 1.0  # no value depends on it
DISTANCE = 89.097796  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -2.64407e-08, -4.76678e-13, 1.55729e-16, -5.17698e-21),
    4: (0.0, 2.80731e-08, 5.71906e-13, 4.69828e-18, 9.8805e-22),
    11: (0.0, 2.75486e-08, -5.79812e-12, 1.88014e-16, -3.27703e-21),
    13: (0.0, -3.05645e-08, -1.00924e-12, 1.85962e-17, -3.80314e-21),
    16: (0.0, 4.76746e-08, -5.15517e-12, -5.36543e-17, 8.33063e-21),
    23: (0.0, -9.16646e-08, 1.25088e-12, -3.67721e-17, -1.08975e-21),
    26: (0.0, -6.96241e-08, 2.69136e-11, -3.05398e-15, 1.12606e-19),
    27: (0.0, 2.16592e-08, 5.90674e-12, 8.32609e-17, -3.33598e-20),
    30: (0.0, 1.80772e-07, 1.05754e-11, 6.915e-16, 1.89377e-20),
    32: (0.0, -1.73909e-08, 5.0743e-12, -9.89619e-17, -1.82632e-20),
    37: (0.0, 7.64004e-08, 8.73773e-12, -2.8515e-16, 4.81104e-20),
    41: (0.0, 1.45715e-07, -1.24981e-10, 7.04755e-14, -1.14853e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-183.1465, 19.722044, 1.56),  # 1
    (-172.17054, 34.263431, None),
    (-461.61726, 32.462803, 1.56),
    (-180.99449, 199.550635, None),
    (-272.56734, 13.359375, 1.56),  # 5
    (-988.74052, 13.790803, None),
    (-326.92312, -13.790803, "mirror"),
    (-988.74052, -13.359375, 1.56),
    (-272.56734, -179.450635, None),
    (1164.40577, 226.600813, "mirror"),  # 10
    (-673.49253, 52.893617, 1.56),
    (-170.57409, 1.0, None),
    (145.84783, 18.775044, 1.56),
    (177.50368, 1.0, None),
    (174.53532, 35.709621, 1.56),  # 15
    (297.00962, 294.044471, None),
    (-2044.05791, -247.356971, "mirror"),
    (160.43373, -10.6875, 1.56),
    (366.71769, -12.0, None),
    (264.23742, 12.0, "mirror"),  # 20
    (366.71769, 10.6875, 1.56),
    (160.43373, 267.356971, None),
    (385.86277, 39.609336, 1.56),
    (-192.31716, 45.851242, None),
    (-210.15146, 15.0, 1.56),  # 25
    (-216.35913, 193.996639, None),
    (224.33623, 28.450755, 1.56),
    (112.85221, 2.259549, None),
    (118.06671, 31.990438, 1.56),
    (-575.87913, 51.431023, None),  # 30
    (0.0, 32.226964, None),
    (739.93426, 27.150099, 1.56),
    (-203.64309, 1.0, None),
    (180.06059, 22.479157, 1.56),
    (737.32257, 1.0, None),  # 35
    (135.4846, 23.362271, 1.56),
    (559.50671, 4.229139, None),
    (120.7016, 24.487231, 1.56),
    (372.54409, 8.973147, None),
    (91.59293, 44.833371, 1.56),  # 40
    (-2636.41853, 6.0, None),  # 41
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
