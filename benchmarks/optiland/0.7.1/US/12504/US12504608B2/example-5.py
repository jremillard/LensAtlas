"""US12504608B2/example-5: zoom lens, 8 elements, 16.23 to 43.1 mm, f/3.61 to 6.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d4, d10, d12, d14
    1: (16.23, 3.61, 28.75, 5.45, 6.44, 6.58),
    2: (34.9, 5.1, 6.96, 6.5, 6.85, 23.57),
    3: (43.1, 6.44, 3.2, 6.5, 7.57, 30.55),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, 1.41225e-04, 3.07007e-08, 9.90101e-09, 0.0),
    13: (0.0, -1.61841e-04, -2.52945e-06, 0.0, 0.0),
    14: (0.0, -2.11078e-04, -1.23425e-06, 1.6606e-10, 4.99808e-11),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (-77.809, 1.5, (1.72916, 54.7)),  # 1
        (17.097, 5.16, None),
        (20.021, 3.05, (1.86966, 20)),
        (27.367, d4, None),
        (55.63, 2.98, (1.56883, 56.4)),  # 5
        (-51.682, 2.2, None),
        (19.665, 4.35, (1.744, 44.8)),
        (-25.43, 0.8, (1.85478, 24.8)),
        (43.298, 2.67, None),
        (INF, d10, None),  # 10: stop
        (-11.905, 2.8, (1.52996, 55.8)),
        (-9.55, d12, None),
        (-44.138, 1.8, (1.52996, 55.8)),
        (-267.817, d14, None),
        (-53.904, 2.68, (1.76385, 48.5)),  # 15
        (-40.703, 9.31, None),
        (INF, 1.24, (1.51633, 64.1)),
        (INF, 0.75, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12504608B2/example-5")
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
    # From surface 16, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[15:-1])
    )
print(json.dumps(out))
