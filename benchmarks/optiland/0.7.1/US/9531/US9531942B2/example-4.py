"""US9531942B2/example-4: camera lens, 10 elements, 56.73 mm, f/1.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 56.73 / 1.25

ROWS = [  # radius, thickness, (index, Abbe number)
    (128.37, 2.46, (1.6968, 55.5)),  # 1
    (265.79, 0.15, None),
    (38.58, 6.84, (1.59282, 68.6)),
    (151.21, 0.15, None),
    (32.44, 3.48, (1.497, 81.6)),  # 5
    (42.87, 0.15, None),
    (26.34, 8.63, (1.497, 81.6)),
    (55.73, 0.5, None),
    (67.07, 4.06, (1.6727, 32.1)),
    (15.01, 5.76, None),  # 10
    (INF, 9.8, None),  # 11: stop
    (-23.63, 3.72, (1.8061, 40.9)),
    (-37.53, 0.17, None),
    (155.81, 6.42, (1.95375, 32.3)),
    (-16.68, 1.08, (1.76182, 26.5)),  # 15
    (24.02, 5.3, (1.95375, 32.3)),
    (INF, 0.83, None),
    (83.25, 2.14, (2.00069, 25.5)),
    (249.6, 10.0, None),
    (INF, 2.8, (1.5168, 64.2)),  # 20
    (INF, 3.540938, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    12: (-1.0, 6.4630286e-06, 1.0670362e-05, -2.0763456e-06, 1.2896918e-07, 2.6103662e-09, -3.3670462e-10, -2.3398034e-11, -3.7339644e-13, 5.0851514e-14, 5.6050217e-15, 3.2955709e-16, 1.0795749e-17, -2.4467662e-19, -7.9345536e-20, -8.8158978e-21, -7.6335102e-22, -5.8620456e-23, -4.1934292e-24),
    13: (-1.0, 3.0945225e-05, 5.9764825e-06, 1.0955266e-06, -1.0398627e-07, -8.4538472e-10, 3.5832138e-10, 2.1720451e-11, 2.3353743e-13, -5.944428e-14, -6.2388575e-15, -3.8333518e-16, -1.5678501e-17, -1.7558536e-19, 4.4642446e-20, 6.0574364e-21, 5.5002855e-22, 4.2532673e-23, 3.0067592e-24),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9531942B2/example-4")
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
