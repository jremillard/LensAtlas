"""US12800890B2/example-4: zoom lens, 12 elements, 12.4 to 29.1 mm, f/4.1 to 6.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, d8, d17, d21
    1: (12.4, 4.1, 18.82, 1.88, 3.22),
    2: (18.7, 5.13, 10.1, 2.57, 11.26),
    3: (29.1, 6.4, 1.38, 6.15, 16.4),
}

ASPHERES = {  # surface: K, A4, A6, A8
    20: (0.0, 3.85197e-04, 2.12676e-06, -1.6019e-08),
    21: (0.0, 3.61567e-04, 1.65279e-06, -1.63872e-08),
}  # fmt: skip


def rows(d8, d17, d21):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (28.261, 1.0, (1.83481, 42.7)),  # 1
        (13.074, 5.81, None),
        (276.885, 1.0, (1.59282, 68.6)),
        (15.738, 2.68, None),
        (19.172, 2.44, (1.85478, 24.8)),  # 5
        (36.771, 2.82, None),
        (-48.2, 1.0, (1.497, 81.5)),
        (-108.437, d8, None),
        (-1511.954, 2.69, (1.48749, 70.2)),
        (-29.176, 2.5, None),  # 10
        (INF, 0.5, None),  # 11: stop
        (20.25, 3.66, (1.83481, 42.7)),
        (-13.782, 1.49, (1.90366, 31.3)),
        (INF, 5.09, None),
        (26.812, 0.9, (1.804, 46.5)),  # 15
        (8.906, 4.06, (1.497, 81.5)),
        (-23.801, d17, None),
        (-23.372, 0.8, (1.60342, 38)),
        (136.314, 2.08, None),
        (-13.181, 2.0, (1.5311, 55.9)),  # 20
        (-18.384, d21, None),
        (-120.0, 4.52, (1.83481, 42.7)),
        (-27.562, 11.71, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12800890B2/example-4")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
