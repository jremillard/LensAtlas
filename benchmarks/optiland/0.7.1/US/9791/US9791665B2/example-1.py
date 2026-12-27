"""US9791665B2/example-1: camera lens, 9 elements, 16.439 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 16.439 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (46.39198, 1.4, (1.58913, 61.13)),  # 1
    (15.90897, 6.0, None),
    (23.52931, 1.5, (1.51633, 64.06)),
    (11.9, 19.063, None),
    (29.26297, 2.677, (1.92286, 20.88)),  # 5
    (66.29971, 1.0, None),
    (38.76689, 4.5, (1.437, 95.1)),
    (-38.76689, 2.0, None),
    (INF, 5.284, None),  # 9: stop
    (-21.45554, 1.31, (1.72825, 28.46)),  # 10
    (21.45554, 6.5, (1.437, 95.1)),
    (-21.45554, 0.15, None),
    (24.69621, 3.7, (1.437, 95.1)),
    (INF, 0.19, None),
    (85.61695, 4.0, (1.6935, 53.18)),  # 15
    (-28.58745, 1.0, None),
    (33.60766, 1.2, (1.48749, 70.44)),
    (15.86058, 22.567, None),
    (INF, 2.5, (1.5168, 64.2)),
    (INF, 2.994, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    3: (0.0, 7.2499585e-05, -5.2247782e-07, 7.5827736e-10, 2.9424859e-11, -1.2641359e-13, -6.4168218e-16, -9.9236488e-19, 6.4223843e-20, -2.2366638e-22),
    4: (0.0, 3.9500628e-05, -7.1471212e-07, 4.4775307e-09, -3.4821755e-10, 8.9449453e-12, -9.7562072e-14, 3.5641856e-16, 1.0126022e-18, -7.8646768e-21),
    15: (0.0, -4.4454184e-05, -2.1645349e-07, 9.0651536e-09, -6.1076738e-10, 1.9547294e-11, -3.6065082e-13, 3.8208114e-15, -2.1646228e-17, 5.0478904e-20),
    16: (0.0, -9.1899597e-06, -3.0060319e-07, 5.255671e-09, -1.1575165e-10, 9.0109921e-13, -6.0438657e-16, -7.2238154e-18, -3.2135033e-19, 1.9706116e-21),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9791665B2/example-1")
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
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[17:-1])
)
print(json.dumps(out))
