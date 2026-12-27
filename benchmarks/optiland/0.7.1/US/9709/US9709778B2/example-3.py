"""US9709778B2/example-3: wide-angle lens, 9 elements, 5.62 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 5.62 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (7.1738, 2.1, (1.78472, 25.68)),  # 1
    (3.283, 1.6573, None),
    (15.2874, 1.6746, (1.80518, 25.42)),
    (4.2077, 1.2388, None),
    (11.2187, 1.6596, (1.95906, 17.47)),  # 5
    (-6.9782, 1.1015, (1.76182, 26.52)),
    (8.9877, 0.2998, None),
    (INF, 0.4, None),  # 8: stop
    (8.709, 3.122, (1.51633, 64.06)),
    (-4.3242, 0.1, None),  # 10
    (-12.2355, 3.511, (1.603, 65.44)),
    (-3.7874, 0.8, (1.72151, 29.23)),
    (-13.8172, 0.1, None),
    (23.5901, 3.0797, (1.603, 65.44)),
    (-4.9787, 1.5047, (1.83481, 42.73)),  # 15
    (-9.4006, 0.6025, None),
    (INF, 0.964, (1.51633, 64.14)),
    (INF, 8.2489, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-0.0104251, 4.9138462e-04, -1.3504726e-05, -4.4627627e-07, 1.5023368e-07),
    10: (-0.40047569, 3.8819966e-04, 2.6700965e-05, -3.9057996e-06, 4.0630642e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9709778B2/example-3")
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
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[15:-1])
)
print(json.dumps(out))
