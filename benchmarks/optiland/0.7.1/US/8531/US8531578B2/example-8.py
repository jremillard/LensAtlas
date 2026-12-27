"""US8531578B2/example-8: miniature camera lens, 4 elements, 0.599 mm, f/2.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 0.599 / 2.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (15.12, 1.4, (1.898, 34.01)),  # 1
    (4.206, 2.648, None),
    (5.115, 1.0, (1.53048, 55.72)),
    (0.689, 1.042, None),
    (2.432, 1.603, (2.0017, 20.64)),  # 5
    (39.577, 0.662, None),
    (INF, 0.391, None),  # 7: stop
    (3.773, 1.867, (1.53048, 55.72)),
    (-0.847, 0.5, None),
    (INF, 0.5, (1.5168, 64.2)),  # 10
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-8.9708, -8.5404e-03, 1.6037e-04, 1.7163e-05, 1.8196e-06, -1.6486e-07),
    4: (-2.0582, 1.4364e-01, -9.2621e-02, 2.4919e-02, -1.8777e-03, -1.2094e-04),
    5: (0.0, -8.1504e-03, 2.8126e-03, -3.3407e-03, 2.02e-03, -3.401e-04),
    6: (0.0, 1.4359e-02, -9.5648e-03, 2.2659e-02, -1.4797e-02, 2.8253e-03),
    8: (0.0, -9.4837e-02, 1.8112e-01, -1.9637e-01, 9.9926e-02, -1.927e-02),
    9: (-2.0, -6.5541e-03, -4.3145e-02, 3.7525e-02, -1.0082e-02, 6.7158e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8531578B2/example-8")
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
