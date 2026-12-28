"""US8531578B2/example-2: wide-angle lens, 4 elements, 0.753 mm, f/2.8. Optiland 0.7.1.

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
    (14.266, 1.198, (1.83481, 42.72)),  # 1
    (3.882, 2.547, None),
    (2.69, 1.0, (1.53048, 55.72)),
    (0.694, 0.859, None),
    (1.967, 1.745, (1.6355, 23.89)),  # 5
    (-6.055, 0.671, None),
    (INF, 0.547, None),  # 7: stop
    (3.184, 1.433, (1.58913, 61.24)),
    (-1.177, 0.9, None),
    (INF, 0.5, (1.5168, 64.2)),  # 10
    (INF, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-30.0, -1.3478e-02, 1.3586e-03, -5.5396e-05, 4.5377e-07, 0.0),
    4: (-1.0, -1.4175e-02, -8.883e-02, 3.8392e-02, -5.0309e-03, 0.0),
    5: (0.0, 5.6194e-02, -6.4821e-02, 2.4513e-02, -3.5021e-03, 0.0),
    6: (0.0, 3.2029e-02, -6.3523e-03, 1.7772e-03, -1.4859e-03, 5.7499e-04),
    9: (-2.0, -2.3177e-02, 9.0449e-02, -4.593e-02, 8.6151e-03, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8531578B2/example-2")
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
