"""US9791665B2/example-2: camera lens, 11 elements, 16.423 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 16.423 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (35.799, 1.323, (1.59282, 68.62)),  # 1
    (15.61105, 3.416, None),
    (20.393, 1.3, (1.48749, 70.4)),
    (12.27578, 4.263, None),
    (28.64975, 1.3, (1.59282, 68.62)),  # 5
    (17.25869, 12.261, None),
    (24.54423, 2.671, (1.7555, 25.07)),
    (67.15651, 2.731, None),
    (45.44696, 5.149, (1.51118, 51.02)),
    (-17.58491, 1.3, (1.72151, 29.24)),  # 10
    (-26.1972, 4.537, None),
    (INF, 2.622, None),  # 12: stop
    (-22.57627, 1.3, (1.844, 24.8)),
    (40.50564, 2.002, None),
    (46.91423, 3.799, (1.55332, 71.68)),  # 15
    (-35.24937, 0.15, None),
    (60.91254, 4.484, (1.59282, 68.62)),
    (-24.43053, 0.15, None),
    (2571.1942, 2.579, (1.67, 51.63)),
    (-40.12451, 1.0, None),  # 20
    (30.9466, 1.3, (1.49831, 65.13)),
    (15.86706, 22.363, None),
    (INF, 2.5, (1.5168, 64.2)),
    (INF, 2.977, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    4: (0.0, -3.4017685e-05, -5.3255848e-07, 1.6413159e-08, -5.0887809e-10, 8.366306e-12, -8.0975816e-14, 4.2913217e-16, -1.0579084e-18, 5.0318999e-22),
    13: (0.0, -5.0368411e-05, 4.3623153e-08, -9.7382105e-10, 3.7464172e-12, 0.0, 0.0, 0.0, 0.0, 0.0),
    20: (0.0, 1.9111821e-05, -7.296068e-08, 2.5253312e-09, -2.5561932e-11, 5.3347742e-14, 8.5054372e-16, -4.6063377e-19, -5.330359e-20, 1.9371533e-22),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9791665B2/example-2")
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
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[21:-1])
)
print(json.dumps(out))
