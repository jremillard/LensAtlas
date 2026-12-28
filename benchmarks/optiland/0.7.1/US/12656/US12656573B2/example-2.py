"""US12656573B2/example-2: camera lens, 7 elements, 12.4 mm, f/1.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5  # not given in the patent
EPD = 12.4 / 1.3
HALF_FIELD = 32.83

ROWS = [  # radius, thickness, (index, Abbe number)
    (-13.635, 1.0, (1.6393, 44.9)),  # 1
    (99.154, 0.39, None),
    (13.334, 3.34, (1.85135, 40.1)),
    (-28.879, 1.16, None),
    (INF, -0.16, None),  # 5: stop
    (18.082, 2.64, (1.834, 37.2)),
    (-19.812, 0.49, (1.95906, 17.5)),
    (16.122, 1.2, None),
    (22.99, 0.49, (1.51742, 52.4)),
    (12.198, 3.91, (1.95375, 32.3)),  # 10
    (-69.042, 4.46, None),
    (58.2, 1.2, (1.6356, 23.9)),
    (10.051, 0.79, None),
    (INF, 1.0, (1.51633, 64.1)),
    (INF, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -9.4996e-05, 8.85709e-08, 8.38781e-09, 0.0, 0.0),
    4: (0.0, 5.89387e-05, 2.33112e-08, 1.02643e-08, 0.0, 0.0),
    12: (0.0, -4.66496e-03, 1.73987e-04, -7.91841e-06, 2.13902e-07, -2.31797e-09),
    13: (0.0, -3.43721e-03, 1.12362e-04, -2.98646e-06, 4.53813e-08, -2.87945e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12656573B2/example-2")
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
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
