"""US9261686B2/example-2: zoom lens, 10 elements, 28.81 to 72.7 mm, f/3.6 to 5.78. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d16, d18
    1: (28.81, 3.6, 33.894, 2.998, 4.942),
    2: (43.48, 4.3, 15.164, 7.352, 9.318),
    3: (72.7, 5.78, 1.2, 13.848, 21.194),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -5.91713e-06, -3.45224e-08, 7.51461e-11),
    8: (0.0, 1.35181e-05, -5.03102e-08, 1.58308e-10),
    13: (0.0, -1.93976e-05, -2.15483e-07, 9.58677e-11),
    14: (0.0, -2.07863e-05, -1.63364e-07, -2.7183e-10),
    17: (0.0, 5.48192e-06, 8.29617e-09, 9.30925e-11),
    18: (0.0, 2.0719e-05, -6.21698e-08, 1.69011e-10),
}  # fmt: skip


def rows(d6, d16, d18):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (40.2348, 1.5, (1.8348, 42.72)),  # 1
        (19.082, 8.545, None),
        (-141.7044, 1.0, (1.8348, 42.72)),
        (85.0798, 1.551, None),
        (34.2084, 2.378, (1.9229, 20.88)),  # 5
        (60.0, d6, None),
        (23.7559, 4.293, (1.6935, 53.2)),
        (-51.0373, 3.0, None),
        (INF, 1.2, None),  # 9: stop
        (121.7331, 2.756, (1.497, 81.61)),  # 10
        (-22.2286, 0.9, (1.699, 30.05)),
        (25.2388, 4.802, None),
        (-111.8307, 1.938, (1.6889, 31.16)),
        (-25.0042, 1.0, None),
        (44.8825, 1.767, (1.4875, 70.44)),  # 15
        (549.603, d16, None),
        (-160.8511, 0.8, (1.8061, 40.73)),
        (34.5945, d18, None),
        (-53.5947, 3.066, (1.6034, 38.01)),
        (-29.9041, 29.17, None),  # 20
        (INF, 2.5, (1.5168, 64.2)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9261686B2/example-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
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
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
