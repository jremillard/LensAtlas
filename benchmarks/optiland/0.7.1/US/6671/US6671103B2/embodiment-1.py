"""US6671103B2/embodiment-1: 2.8x compact camera zoom at three positions. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618

POSITIONS = {  # entrance pupil diameter, half field, d4, d10, d13
    "1": (2.326389, 34.2, 17.15, 3.05, 3.44),
    "2": (3.34026, 19.0, 5.3, 2.77, 11.72),
    "3": (3.82, 13.4, 1.12, 2.5, 19.99),
}

ASPHERES = {  # K, A4 to A10
    2: (-1.3, 3.91358e-04, 2.47171e-07, -3.57102e-08, 4.67101e-10),
    6: (0.00685202, -2.8348e-04, 3.56671e-06, -1.2228e-06, 4.61961e-08),
}


def rows(d4, d10, d13):
    """(radius, thickness, (index, Abbe number) or None) for surfaces 1 to 17."""
    return [
        (95.655, 1.5, (1.80238, 40.8)),
        (5.705, 2.18, None),
        (10.647, 2.05, (1.846659, 23.8)),
        (31.989, d4, None),
        (INF, 0.8, None),  # stop
        (6.035, 2.24, (1.7433, 49.2)),
        (-14.355, 0.7, (1.674788, 34.4)),
        (5.311, 0.68, None),
        (24.734, 1.2, (1.847, 23.8)),
        (-6224.56, d10, None),
        (19.837, 0.6, (1.846659, 23.8)),
        (9.564, 1.8, (1.48749, 70.2)),
        (-23.098, d13, None),
        (16.0, 1.65, (1.487, 70.4)),
        (-383.541, 1.5, None),
        (INF, 3.1, (1.51633, 64.2)),
        (INF, 4.355, None),
    ]


def build(table, epd, half_field):
    lens = Optic("US6671103B2/embodiment-1")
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
            is_stop=i == 5,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    for fraction in (0, 0.7, 1):
        lens.fields.add(y=fraction * half_field)
    for w in (0.4861327, D, 0.6562725):
        lens.wavelengths.add(w, is_primary=w == D)
    return lens


out = {}
for name, (epd, half_field, *spaces) in POSITIONS.items():
    out[f"f_{name}"] = float(np.ravel(build(rows(*spaces), epd, half_field).paraxial.f2())[0])
print(json.dumps(out))
