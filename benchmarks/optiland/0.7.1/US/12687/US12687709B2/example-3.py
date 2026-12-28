"""US12687709B2/example-3: telephoto lens, 16 elements, 112.7 mm, f/2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 112.7 / 2.92
HALF_FIELD = 10.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (355.1676, 3.588, (1.83327, 42.78)),  # 1
    (-285.0651, 4.067, None),
    (69.2281, 2.242, (1.85451, 25.15)),
    (35.8609, 7.035, (1.59319, 67.9)),
    (290.9476, 0.2, None),  # 5
    (51.7012, 5.811, (1.59319, 67.9)),
    (490.4661, 2.233, None),
    (-343.8397, 1.159, (1.5186, 69.89)),
    (43.0965, 5.534, None),
    (235.9802, 1.189, (1.72047, 34.71)),  # 10
    (32.9473, 2.618, (1.94594, 17.98)),
    (56.6601, 23.545, None),
    (INF, 22.608, None),  # 13: stop
    (126.3547, 2.4, (1.83369, 42.76)),
    (-603.5933, 0.22, None),  # 15
    (69.9801, 1.1, (1.85451, 25.15)),
    (34.331, 5.8, (1.59319, 67.9)),
    (-90.9674, 3.338, None),
    (219.3497, 1.198, (1.9418, 30.88)),
    (48.5362, 2.0, None),  # 20
    (113.6761, 1.2, (1.5186, 69.89)),
    (26.146, 3.256, (1.94594, 17.98)),
    (34.4512, 3.0, None),
    (38.6884, 1.1, (2.00069, 25.46)),
    (23.5045, 7.441, (1.8061, 40.97)),  # 25
    (293.6016, 19.2, None),
    (-20.7242, 2.129, (1.5168, 64.13)),
    (-33.3932, 18.233138, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -7.80076e-08, 7.83037e-11, -1.44363e-13, 0.0, 0.0),
    27: (0.0, 1.27301e-05, 1.49611e-08, 9.59928e-12, -4.03456e-15, 3.2657e-16),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12687709B2/example-3")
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
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
