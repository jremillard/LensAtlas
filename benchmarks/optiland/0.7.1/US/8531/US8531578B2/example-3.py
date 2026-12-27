"""US8531578B2/example-3: miniature camera lens, 4 elements, 0.753 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 0.753 / 2.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (13.984, 1.2, (1.83481, 42.72)),  # 1
    (3.657, 2.473, None),
    (2.957, 1.0, (1.53048, 55.72)),
    (0.692, 0.863, None),
    (2.001, 1.65, (1.80542, 26.13)),  # 5
    (-11.213, 0.646, None),
    (INF, 0.385, None),  # 7: stop
    (5.618, 1.513, (1.53048, 55.72)),
    (-0.907, 0.9, None),
    (INF, 0.5, (1.5168, 64.2)),  # 10
    (INF, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-30.0, -1.7603e-02, 2.2353e-03, -1.4527e-04, 4.0508e-06, 0.0),
    4: (-1.0, -4.767e-02, -6.3674e-02, 3.2022e-02, -4.5557e-03, 0.0),
    5: (0.0, 3.0319e-02, -4.64e-02, 1.9102e-02, -2.8174e-03, 0.0),
    6: (0.0, 1.0089e-03, 1.9847e-02, -8.0153e-03, -4.528e-04, 8.411e-04),
    8: (0.0, -1.8624e-01, 2.8312e-01, -3.0529e-01, 1.2919e-01, 0.0),
    9: (-2.0, -1.5315e-01, 1.3069e-01, -9.6264e-02, 2.8352e-02, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8531578B2/example-3")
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
# From surface 9, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[8:-1])
print(json.dumps(out))
