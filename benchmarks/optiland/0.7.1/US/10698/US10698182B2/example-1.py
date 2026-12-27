"""US10698182B2/example-1: wide-angle lens, 10 elements, 16.495 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 16.495 / 2.08

ROWS = [  # radius, thickness, (index, Abbe number)
    (49.99907, 1.0, (1.67877, 60.17)),  # 1
    (11.49414, 6.999, None),
    (333.42241, 3.0, (1.5168, 64.2)),
    (-85.68371, 4.7, None),
    (-82.57288, 1.51, (1.64769, 33.79)),  # 5
    (18.57497, 4.155, (1.883, 39.22)),
    (-30.43151, 4.514, None),
    (INF, 3.615, None),  # 8: stop
    (-25.22876, 2.4, (1.9027, 31)),
    (-55.55537, 0.324, None),  # 10
    (INF, 5.254, (1.6968, 55.53)),
    (-10.52781, 0.92, (1.58144, 40.75)),
    (29.72386, 4.804, (1.7725, 49.6)),
    (-15.99851, 2.841, None),
    (-100.00002, 0.54, (1.74, 28.3)),  # 15
    (24.4062, 6.18, None),
    (72.322, 2.1, (1.755, 52.32)),
    (-132.74874, 11.052, None),
    (INF, 2.85, (1.5168, 64.2)),
    (INF, 1.001, None),  # 20
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (0.0, 8.9845228e-04, -7.0632678e-04, 3.7162599e-04, -1.4109654e-04, 4.358681e-05, -1.0722602e-05, 1.8668779e-06, -1.9572054e-07, 8.4643555e-09, 6.7371574e-11, 9.4300862e-11, -3.0563065e-11, 4.0239857e-12, -3.1174946e-13, 1.4232554e-14, -2.9366171e-16, 0.0, 0.0),
    4: (0.0, 0.0, -2.5071534e-05, 6.4393016e-05, -3.0588465e-05, 5.3225907e-06, 3.3071162e-07, -2.6368534e-07, 2.8351776e-08, 2.7471827e-09, -8.381318e-10, 3.5983009e-11, 7.4466144e-12, -8.608843e-13, -2.7974665e-15, 4.4168709e-15, -1.7606302e-16, 0.0, 0.0),
    9: (0.0, 2.5097885e-05, 2.013996e-04, -3.6576121e-05, 2.0427918e-05, -7.8228592e-07, -2.6821772e-06, 6.0706585e-07, 1.0153684e-07, -4.753517e-08, -5.7018271e-10, 1.9311524e-09, -9.5624166e-11, -4.0934456e-11, 2.2550141e-12, 4.6769733e-13, 4.9096846e-14, -1.9040656e-14, 1.1056897e-15),
    10: (0.0, 3.5069803e-04, 9.7584326e-05, -1.4201324e-05, 4.4695466e-05, -1.0619361e-05, -2.6833438e-06, 1.2424808e-06, 5.7366241e-08, -7.6047373e-08, 2.8161896e-09, 2.6351185e-09, -2.0969545e-10, -5.2943813e-11, 5.6081474e-12, 5.6341172e-13, -6.9224865e-14, -2.6085299e-15, 3.4742515e-16),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10698182B2/example-1")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
        }
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[17:-1])
)
print(json.dumps(out))
