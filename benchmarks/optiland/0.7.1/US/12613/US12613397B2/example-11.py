"""US12613397B2/example-11: camera lens, 13 elements, 56.71 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 56.71 / 1.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (-104.9851, 1.5005, (1.60562, 43.88)),  # 1
    (45.6368, 4.6429, None),
    (56.0251, 6.0003, (1.80225, 45.45)),
    (-360.0544, 8.29, None),
    (56.3702, 7.4604, (1.59349, 67.33)),  # 5
    (-69.849, 1.5005, (1.6727, 32.17)),
    (-214.7762, 5.2554, None),
    (INF, 7.1657, None),  # 8: stop
    (-48.4997, 1.5102, (1.738, 32.33)),
    (36.8831, 3.7567, (2.00272, 19.32)),  # 10
    (148.6751, 4.8873, None),
    (-36.0999, 1.0003, (1.64769, 33.84)),
    (121.9219, 0.3061, None),
    (98.6177, 6.2984, (1.6935, 53.2)),
    (-38.6205, 1.5, None),  # 15
    (79.0409, 1.2501, (1.738, 32.33)),
    (43.0602, 13.492, (1.497, 81.54)),
    (-30.3373, 1.5, None),
    (52.2076, 7.7147, (2.00069, 25.46)),
    (-112.2028, 1.5202, (1.7888, 28.43)),  # 20
    (30.0982, 13.8385, None),
    (-65.8647, 1.0004, (1.94595, 17.98)),
    (-138.2921, 18.8338, None),
    (INF, 3.2, (1.5168, 64.2)),
    (INF, 1.115, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    3: (0.0, 6.0246848e-07, 5.3758084e-10, -4.8956611e-13, 7.2466372e-15, -9.2212175e-18, -4.321341e-20, -1.1410614e-22, 8.5519999e-25, -9.8707007e-28),
    4: (0.0, -1.6016483e-07, -2.8345217e-10, 5.6586039e-12, -1.4111265e-14, -3.034878e-17, 1.7680421e-19, -1.6505747e-22, -2.6511387e-25, 4.1390939e-28),
    14: (0.0, -7.369319e-06, 3.7626865e-09, 6.8793976e-11, -4.148789e-13, 8.3611542e-16, -1.821768e-19, -3.2085114e-21, 1.0552196e-23, -3.1898168e-26),
    15: (0.0, 4.9239754e-06, 4.2591397e-09, 3.6590867e-11, -4.711456e-14, -1.7527013e-16, 8.1207994e-19, -4.0699041e-21, 1.7595802e-23, -3.9077483e-26),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12613397B2/example-11")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "even_asphere",
            "conic": conic,
            "coefficients": [0.0, *terms],  # starts with r^2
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[22:-1])
)
print(json.dumps(out))
