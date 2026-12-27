"""US8531578B2/example-18: miniature camera lens, 4 elements, 0.855 mm, f/2.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 0.855 / 2.79

ROWS = [  # radius, thickness, (index, Abbe number)
    (15.904, 1.4, (1.883, 40.81)),  # 1
    (4.45, 2.69, None),
    (-93.715, 1.0, (1.53048, 55.72)),
    (1.037, 1.06, None),
    (2.407, 1.433, (2.0017, 20.64)),  # 5
    (150.42, 0.643, None),
    (INF, 0.539, None),  # 7: stop
    (2.865, 1.747, (1.53048, 55.72)),
    (-1.239, 0.5, None),
    (INF, 0.5, (1.5168, 64.2)),  # 10
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-5.0, 7.2028e-05, -4.7541e-05, -4.9807e-06, 1.0917e-06, -4.1925e-08),
    4: (-2.6295, 1.6884e-01, -9.2907e-02, 2.4144e-02, -1.467e-03, -2.3485e-04),
    5: (0.0, -6.6165e-03, -8.9634e-03, 1.1261e-03, 1.8961e-03, -5.1884e-04),
    6: (0.0, -6.075e-03, -4.9882e-04, 1.9403e-02, -1.4315e-02, 2.7769e-03),
    8: (0.0, -9.7847e-02, 1.3276e-01, -1.0979e-01, 4.5566e-02, -7.8168e-03),
    9: (-2.0, -9.815e-03, -9.7246e-03, 2.4119e-02, -9.2684e-03, 1.0023e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8531578B2/example-18")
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
