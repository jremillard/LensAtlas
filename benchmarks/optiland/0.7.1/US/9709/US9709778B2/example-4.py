"""US9709778B2/example-4: wide-angle lens, 10 elements, 5.09 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 5.09 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.4972, 0.8, (1.755, 52.32)),  # 1
    (3.6666, 1.9227, None),
    (26.2067, 2.3002, (1.83481, 42.72)),
    (4.7268, 0.759, None),
    (13.8538, 1.8, (1.902, 25.1)),  # 5
    (-15.699, 0.332, None),
    (-13.6977, 1.2632, (1.58144, 40.89)),
    (6.2716, 0.4132, None),
    (8.7704, 1.5289, (1.59282, 68.63)),
    (-13.9656, 0.3, None),  # 10
    (INF, 0.4002, None),  # 11: stop
    (-23.7612, 2.7466, (1.497, 81.61)),
    (-5.5818, 2.0, None),
    (-194.8426, 3.3238, (1.59282, 68.63)),
    (-5.8538, 0.8002, (1.91082, 35.25)),  # 15
    (-12.2478, 0.1, None),
    (20.3556, 2.4697, (1.497, 81.61)),
    (-7.1828, 0.6879, (1.91082, 35.25)),
    (-11.5155, 0.544, None),
    (INF, 0.8704, (1.51633, 64.14)),  # 20
    (INF, 8.6026, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-0.42613402, -6.2279439e-05, 9.3755264e-05, -1.8169543e-05, 1.6147164e-06),
    6: (4.6603977, -2.1506448e-04, 5.1839046e-05, -1.8751072e-05, 1.6078629e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9709778B2/example-4")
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
