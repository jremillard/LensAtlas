"""US7126762B2/example-3: zoom lens, 8 elements, 6.27 to 35.75 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, d2, d8, d14, d16, d18; F/4 is assumed, no result depends on it
    1: (6.27, 4.0, 0.7, 20.455, 4.043, 4.516, 1.09598),
    2: (15.51, 4.0, 10.61, 6.458, 5.439, 7.208, 1.102003),
    3: (35.75, 4.0, 19.513, 1.3, 16.21, 6.278, 1.075934),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -3.83568e-04, 1.83304e-05, -3.13805e-07, 1.98261e-09),
    6: (0.0, -3.03719e-04, 1.89967e-05, -1.77718e-07, -4.73229e-10),
    12: (0.0, -7.36461e-04, -3.05869e-05, 5.66695e-07, -1.07953e-07),
}  # fmt: skip


def rows(d2, d8, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (26.272, 2.65, (1.58913, 61.24)),  # 1
        (265.286, d2, None),
        (22.422, 1.0, (1.8061, 33.27)),
        (8.291, 2.975, None),
        (-106.709, 1.1, (1.66547, 55.18)),  # 5
        (8.615, 0.72, None),
        (8.956, 2.0, (1.84666, 23.78)),
        (21.731, d8, None),  # 8: stop
        (INF, 0.81, None),
        (6.353, 1.62, (1.6968, 55.48)),  # 10
        (204.179, 1.056, None),
        (8.249, 1.71, (1.66547, 55.18)),
        (-114.594, 0.63, (1.84666, 23.78)),
        (4.824, d14, None),
        (13.117, 1.85, (1.84666, 23.78)),  # 15
        (133.708, d16, None),
        (INF, 0.9, (1.5168, 64.2)),
        (INF, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7126762B2/example-3")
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
