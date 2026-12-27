"""US10690893B2/example-2: camera lens, 11 elements, 24.522 mm, f/2.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 24.522 / 2.78

ROWS = [  # radius, thickness, (index, Abbe number)
    (-920.32691, 1.8, (1.48749, 70.24)),  # 1
    (14.56224, 6.553, None),
    (42.62653, 3.448, (1.69714, 56.64)),
    (-35.96338, 3.152, None),
    (-28.40561, 1.3, (1.59973, 38.03)),  # 5
    (22.70481, 1.0, None),
    (27.48814, 4.605, (1.79999, 48)),
    (-14.60566, 1.312, (1.55829, 44.07)),
    (65.92328, 8.012, None),
    (INF, 2.5, None),  # 10: stop
    (30.65292, 2.506, (1.79999, 27.23)),
    (-111.24384, 2.638, None),
    (18.16352, 2.833, (1.56321, 43.15)),
    (11.37307, 3.5, None),
    (INF, 4.636, (1.497, 81.61)),  # 15
    (-9.49637, 1.0, (1.86826, 21.59)),
    (-835.50956, 5.904, None),
    (-21.08084, 3.342, (1.89401, 38.6)),
    (-15.20987, 0.3, None),
    (64.62855, 4.658, (1.80348, 40.45)),  # 20
    (-45.02296, 5.0, None),
    (INF, 1.0, (1.51633, 64.14)),
    (INF, 14.352, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A15
    20: (0.0, 3.3306691e-20, -1.3787514e-06, -6.0741244e-06, 7.2702382e-07, 7.2942088e-08, -1.9065327e-08, 7.887655e-12, 1.980351e-10, -6.0417744e-12, -9.5317863e-13, 4.2609183e-14, 1.8325306e-15, -9.2863835e-17),
    21: (0.0, 1.6653345e-20, -8.4134939e-07, -4.3751197e-06, 2.8685558e-07, 9.3256132e-08, -1.2754837e-08, -6.957484e-10, 1.6376365e-10, 4.0355928e-13, -9.0654578e-13, 1.695169e-14, 1.9460777e-15, -5.5618455e-17),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10690893B2/example-2")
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
# From surface 21, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[20:-1])
)
print(json.dumps(out))
