"""Lithography lens with a concave mirror, 193 nm, NA 0.6, embodiment 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.4  # nm
STOP = 37
EPD = 1.0  # no value depends on it
DISTANCE = 160.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    21: (0.0, -2.389e-09, -4.7113e-15, -2.0522e-19, 8.3649e-24),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 98.99633, None),  # 1
    (1140.2648, 40.0, 1.50138),
    (-579.11541, 255.01123, None),
    (1182.8555, 15.0, 1.56019),
    (409.99148, 124.15981, None),  # 5
    (1269.2539, 30.0, 1.56019),
    (-1392.044, 366.83229, None),
    (-269.86608, 15.0, 1.56019),
    (-2727.507, 70.0, None),
    (0.0, 0.0, None),  # 10
    (-443.32063, -70.0, "mirror"),
    (-2727.5073, -15.0, 1.56019),
    (-269.86608, -366.83229, None),
    (-1392.0438, -30.0, 1.56019),
    (1269.254, -124.15981, None),  # 15
    (409.99148, -15.0, 1.56019),
    (1182.856, -255.01123, None),
    (-579.11541, -40.0, 1.50138),
    (1140.265, -98.93633, None),
    (0.0, 73.73678, "mirror"),  # 20
    (-1617.551, 30.0, 1.56019),
    (-946.74609, 0.1, None),
    (443.20483, 30.0, 1.50138),
    (-613.15563, 5.0, None),
    (-1133.726, 24.0, 1.56019),  # 25
    (624.49548, 10.94895, None),
    (-718.16831, 24.0, 1.56019),
    (413.72496, 14.47012, None),
    (568.99448, 30.0, 1.50138),
    (-356.83594, 2.54622, None),  # 30
    (-303.6646, 35.0, 1.56019),
    (-748.52031, 0.1, None),
    (1067.1791, 35.0, 1.50138),
    (-916.15492, 732.19624, None),
    (639.63609, 40.0, 1.56019),  # 35
    (-1837.83, 1.0, None),
    (0.0, 32.10226, None),
    (851.14867, 30.0, 1.56019),
    (596.88123, 1.26, None),
    (256.43786, 50.0, 1.50138),  # 40
    (4113.7562, 18.94853, None),
    (-477.89543, 88.37165, 1.56019),
    (-606.10781, 0.51272, None),
    (690.95035, 32.52509, 1.50138),
    (-3442.72, 0.36748, None),  # 45
    (153.43477, 69.82314, 1.56019),
    (132.23252, 14.68969, None),
    (145.32257, 45.19542, 1.56019),
    (1541.2643, 4.2, None),
    (-1123.784, 22.68, 1.56019),  # 50
    (1762.6893, 1.91993, None),
    (685.77175, 31.1423, 1.56019),
    (958.60472, 2.25212, None),
    (399.11389, 31.27391, 1.56019),
    (5403.6305, 15.0, None),  # 55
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
print(json.dumps(out))
