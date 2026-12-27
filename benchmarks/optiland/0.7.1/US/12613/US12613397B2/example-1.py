"""US12613397B2/example-1: camera lens, 14 elements, 56.67 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 56.67 / 1.75

ROWS = [  # radius, thickness, (index, Abbe number)
    (189.7752, 1.7, (1.5927, 35.45)),  # 1
    (38.4658, 1.68, None),
    (39.4444, 4.37, (1.95375, 32.31)),
    (58.6361, 15.47, None),
    (47.1747, 3.88, (2.05091, 26.95)),  # 5
    (195.3507, 2.98, None),
    (46.9048, 4.47, (1.497, 81.61)),
    (-330.299, 1.22, (1.7888, 28.43)),
    (42.5483, 4.26, None),
    (INF, 6.65, None),  # 10: stop
    (-67.7803, 3.88, (1.7721, 49.3)),
    (-29.6594, 0.64, None),
    (-28.4983, 1.17, (1.62589, 35.71)),
    (23.5438, 12.44, (1.59283, 68.63)),
    (-27.7112, 0.7, None),  # 15
    (-28.8287, 1.23, (1.7888, 28.43)),
    (52.3351, 7.52, (2.00069, 25.43)),
    (-44.4459, 3.51, None),
    (94.8433, 7.76, (1.8485, 43.79)),
    (-39.6921, 1.36, (1.59551, 39.22)),  # 20
    (58.6314, 5.06, None),
    (-76.6425, 1.24, (1.54072, 47.23)),
    (-750.3849, 4.11, None),
    (-299.9968, 3.5, (1.68863, 31.2)),
    (-593.4954, 17.4498, None),  # 25
    (INF, 3.2, (1.5168, 64.2)),
    (INF, 1.0582, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    11: (0.0, -9.713474e-06, -1.5209098e-07, 3.5418863e-09, -5.5997685e-11, 5.5503196e-13, -3.4564182e-15, 1.3078108e-17, -2.732998e-20, 2.39775e-23),
    12: (0.0, -1.9062669e-06, -1.2250081e-07, 2.8717554e-09, -4.4123528e-11, 4.2981705e-13, -2.6519418e-15, 1.0024634e-17, -2.113945e-20, 1.8963057e-23),
    24: (0.0, -2.3970257e-05, -9.8719288e-09, -2.3513245e-11, 7.9437317e-13, -6.7634995e-15, 2.801317e-17, -5.8875024e-20, 5.6671369e-23, -1.505705e-26),
    25: (0.0, -1.9100502e-05, -2.9730877e-08, 3.1883941e-10, -1.9712131e-12, 7.8749013e-15, -2.0296268e-17, 3.3821126e-20, -3.3769127e-23, 1.559849e-26),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12613397B2/example-1")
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
# From surface 25, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[24:-1])
)
print(json.dumps(out))
