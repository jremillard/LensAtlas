"""US9791665B2/example-5: camera lens, 9 elements, 16.431 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 16.431 / 1.85

ROWS = [  # radius, thickness, (index, Abbe number)
    (24.81991, 1.3, (1.59282, 68.62)),  # 1
    (14.56143, 6.071, None),
    (32.33422, 1.3, (1.51633, 64.06)),
    (11.63763, 19.486, None),
    (30.53515, 2.775, (1.84666, 23.78)),  # 5
    (95.09411, 1.557, None),
    (65.0405, 3.845, (1.437, 95.1)),
    (-32.9371, 2.0, None),
    (INF, 5.127, None),  # 9: stop
    (-20.19167, 1.3, (1.71736, 29.5)),  # 10
    (24.36111, 5.03, (1.437, 95.1)),
    (-27.7601, 0.15, None),
    (26.85919, 4.562, (1.59282, 68.62)),
    (-49.34513, 0.15, None),
    (234.61037, 2.949, (1.6935, 53.18)),  # 15
    (-34.32621, 1.0, None),
    (30.6243, 1.3, (1.58913, 61.25)),
    (16.15025, 22.098, None),
    (INF, 2.5, (1.5168, 64.2)),
    (INF, 2.988, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    3: (0.0, 2.8389812e-05, -4.2128009e-07, 2.6630661e-09, 1.967935e-12, -7.6121466e-14, -2.2786345e-16, 1.8895889e-18, 1.6589676e-20, -8.2512638e-23),
    4: (0.0, -1.3466132e-05, -4.1060531e-07, 9.9723366e-11, -3.021311e-10, 8.8140831e-12, -1.0302804e-13, 3.674094e-16, 1.5494449e-18, -1.0799365e-20),
    15: (0.0, -2.9436571e-05, -5.0529376e-08, 1.4723991e-08, -6.4624959e-10, 1.9315506e-11, -3.5516639e-13, 3.8618706e-15, -2.2599932e-17, 5.4775753e-20),
    16: (0.0, 9.773581e-06, -1.4023466e-07, 1.0397086e-08, -1.6212833e-10, 1.1995798e-12, 3.815974e-16, -2.7646707e-17, -1.5337859e-19, 1.5205826e-21),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9791665B2/example-5")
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
