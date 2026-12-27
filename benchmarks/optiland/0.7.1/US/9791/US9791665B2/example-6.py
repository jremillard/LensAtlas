"""US9791665B2/example-6: camera lens, 9 elements, 16.43 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 16.43 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (35.54278, 1.4, (1.59282, 68.62)),  # 1
    (15.0, 3.885, None),
    (23.97551, 1.449, (1.43875, 94.94)),
    (11.50548, 20.842, None),
    (26.80074, 2.737, (1.80809, 22.76)),  # 5
    (59.97779, 4.046, (1.437, 95.1)),
    (-29.64569, 2.189, None),
    (INF, 4.549, None),  # 8: stop
    (-18.61586, 1.3, (1.68893, 31.16)),
    (18.61586, 5.506, (1.497, 81.61)),  # 10
    (-28.08973, 0.163, None),
    (28.88723, 3.813, (1.55332, 71.68)),
    (-97.45766, 0.15, None),
    (122.38861, 3.464, (1.6779, 54.89)),
    (-27.79797, 1.0, None),  # 15
    (30.34694, 1.3, (1.58913, 61.25)),
    (16.04876, 21.706, None),
    (INF, 2.5, (1.5168, 64.2)),
    (INF, 2.96, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    3: (0.0, 1.0400164e-04, -9.0476901e-07, 3.9082158e-09, 3.1061581e-12, -5.4728707e-14, -1.978394e-16, 1.0334147e-18, 9.6795547e-21, -4.1306684e-23),
    4: (0.0, 7.9454147e-05, -1.129835e-06, 7.1593164e-09, -3.4240628e-10, 7.7731356e-12, -8.9298218e-14, 4.7779905e-16, -7.1504662e-19, -2.2785618e-21),
    14: (0.0, -3.3922803e-05, 2.1901468e-09, 1.1470998e-08, -7.6059398e-10, 2.624647e-11, -5.1191782e-13, 5.6865629e-15, -3.3481402e-17, 8.1214649e-20),
    15: (0.0, 1.0081507e-05, -2.9741676e-07, 1.0283021e-08, -1.528697e-10, 8.8540216e-13, 1.073675e-15, 4.6492192e-18, -4.4318522e-19, 2.2293327e-21),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9791665B2/example-6")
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
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[16:-1])
)
print(json.dumps(out))
