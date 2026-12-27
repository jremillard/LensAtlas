"""US8405915B2/example-10: camera lens, 21 elements, 81.6 mm, f/4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 28
EPD = 81.6 / 4.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (129.9076, 3.6, (1.83481, 42.7)),  # 1
    (75.6303, 8.5, (1.49782, 82.6)),
    (442.7333, 0.1, None),
    (110.924, 7.5, (1.49782, 82.6)),
    (-816.2615, 11.0323, None),  # 5
    (85.9708, 3.2, (1.84666, 23.8)),
    (62.0564, 9.0, (1.58913, 61.2)),
    (598.8161, 2.0, None),
    (884.9284, 2.0, (1.7905, 45)),
    (71.3911, 4.2, None),  # 10
    (-106.639, 2.0, (1.755, 52.3)),
    (36.8443, 6.0, (1.80809, 22.8)),
    (-267.9233, 1.8, None),
    (-62.3635, 1.7, (1.804, 46.6)),
    (94.6941, 48.6029, None),  # 15
    (144.0036, 4.0, (1.744, 44.8)),
    (-91.4279, 0.1, None),
    (64.8767, 8.4, (1.603, 65.5)),
    (-64.8767, 1.8, (1.84666, 23.8)),
    (1898.9739, 0.1, None),  # 20
    (68.6533, 2.3, (1.48749, 70.5)),
    (136.9385, 13.9941, None),
    (129.025, 1.3, (1.62004, 36.3)),
    (57.4273, 1.8, None),
    (-92.5865, 3.1, (1.79504, 28.7)),  # 25
    (-27.0013, 1.3, (1.744, 44.8)),
    (332.0147, 4.1, None),
    (INF, 26.2541, None),  # 28: stop
    (27.5541, 4.2, (1.48749, 70.5)),
    (167.5525, 7.1, None),  # 30
    (55.7759, 1.3, (1.7552, 27.5)),
    (18.2265, 8.6, (1.51823, 58.9)),
    (-60.8589, 6.1601, None),
    (-27.7779, 1.3, (1.804, 46.6)),
    (27.7779, 5.6, (1.78472, 25.7)),  # 35
    (-84.52, 45.657028, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 1.1546e-06, 2.2711e-10, 6.5905e-13, -2.0618e-16),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8405915B2/example-10")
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
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
