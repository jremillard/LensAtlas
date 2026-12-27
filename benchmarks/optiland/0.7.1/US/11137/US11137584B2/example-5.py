"""US11137584B2/example-5: wide-angle lens, 10 elements, 16.33 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 16.33 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (20.023, 0.99, (1.56384, 60.67)),  # 1
    (8.57, 2.81, None),
    (13.741, 1.0, (1.51633, 64.06)),
    (9.846, 4.64, None),
    (16.783, 1.99, (1.741, 52.64)),  # 5
    (41.279, 3.75, None),
    (INF, 1.5, None),  # 7: stop
    (49.014, 2.79, (1.883, 39.22)),
    (-11.838, 1.01, (1.54814, 45.78)),
    (88.794, 1.51, None),  # 10
    (-16.37, 2.16, (1.58313, 59.38)),
    (-10.027, 0.11, None),
    (-11.061, 0.99, (1.68893, 31.07)),
    (25.915, 5.3, (1.64, 60.08)),
    (-12.695, 3.16, None),  # 15
    (111.029, 3.11, (1.6516, 58.55)),
    (-31.109, 2.11, None),
    (-22.014, 1.24, (1.71736, 29.52)),
    (-85.882, 11.31, None),
    (INF, 2.85, (1.51633, 64.14)),  # 20
    (INF, 0.99, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.7325805e-04, 1.6383675e-06, -1.9275738e-08, -1.1710974e-11),
    4: (0.0, -2.4963089e-04, 3.4939765e-08, -9.4399118e-09, -3.7275476e-10),
    11: (0.0, -2.1752532e-04, -8.7320227e-07, -2.5027984e-08, 3.1036295e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11137584B2/example-5")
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
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[18:-1])
)
print(json.dumps(out))
