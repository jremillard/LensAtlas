"""US9531942B2/example-5: camera lens, 10 elements, 56.75 mm, f/1.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 56.75 / 1.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (56.98, 2.61, (1.6968, 55.5)),  # 1
    (73.81, 0.15, None),
    (45.04, 6.47, (1.497, 81.6)),
    (282.62, 0.15, None),
    (36.67, 3.4, (1.497, 81.6)),  # 5
    (50.74, 0.15, None),
    (29.69, 12.77, (1.91082, 35.3)),
    (39.26, 0.72, None),
    (51.65, 1.2, (1.84666, 23.8)),
    (15.69, 6.04, None),  # 10
    (INF, 9.88, None),  # 11: stop
    (-91.92, 2.9, (1.8061, 40.9)),
    (175.11, 0.23, None),
    (INF, 5.87, (1.95375, 32.3)),
    (-16.21, 1.17, (1.78472, 25.7)),  # 15
    (31.46, 5.87, (1.95375, 32.3)),
    (-61.23, 0.86, None),
    (128.91, 2.12, (2.00069, 25.5)),
    (-1721.89, 10.0, None),
    (INF, 2.8, (1.5168, 64.2)),  # 20
    (INF, 4.211912, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    12: (-1.0, -1.859695e-05, -7.5650825e-05, -1.1457091e-06, 1.8461225e-07, 4.2023954e-09, -3.1989217e-10, -2.4861296e-11, -5.1551585e-13, 4.1625728e-14, 5.0490699e-15, 2.9587829e-16, 8.7354972e-18, -3.6961409e-19, -8.6732385e-20, -9.2383532e-21, -7.8667423e-22, -5.986492e-23, -4.2577717e-24),
    13: (-1.0, 1.064242e-05, -7.7574207e-05, 2.2802053e-06, -2.750644e-09, -5.5285163e-10, 2.4912432e-10, 1.7566501e-11, 2.0782484e-13, -5.5321508e-14, -6.0875835e-15, -3.914564e-16, -1.7185854e-17, -3.0716655e-19, 3.5674115e-20, 5.5220855e-21, 5.2065229e-22, 4.1012233e-23, 2.9313767e-24),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9531942B2/example-5")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
