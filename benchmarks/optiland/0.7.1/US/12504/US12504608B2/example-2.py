"""US12504608B2/example-2: zoom lens, 9 elements, 15.37 to 43.1 mm, f/3.6 to 6.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d4, d10, d12, d14, d16
    1: (15.37, 3.6, 28.75, 5.04, 2.16, 3.13, 1.2),
    2: (29.58, 5.1, 9.05, 4.05, 3.14, 2.98, 12.9),
    3: (43.1, 6.44, 2.85, 4.2, 2.99, 3.08, 24.13),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    12: (0.0, 1.82762e-04, 1.07093e-06, 2.26228e-08, 0.0, 0.0),
    15: (0.0, -8.40887e-04, 5.52694e-06, -2.71953e-07, 0.0, 0.0),
    16: (0.0, -6.8045e-04, 6.8448e-06, -1.5878e-07, 8.96963e-10, 3.78436e-12),
}  # fmt: skip


def rows(d4, d10, d12, d14, d16):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (-341.387, 1.5, (1.72916, 54.7)),  # 1
        (16.611, 7.01, None),
        (20.001, 2.36, (1.86966, 20)),
        (25.742, d4, None),
        (91.61, 2.86, (1.48749, 70.2)),  # 5
        (-37.884, 0.8, None),
        (12.397, 3.07, (1.497, 81.5)),
        (-29.591, 0.8, (1.84666, 23.9)),
        (-101.644, 2.19, None),
        (INF, d10, None),  # 10: stop
        (-9.274, 2.67, (1.52996, 55.8)),
        (-7.981, d12, None),
        (-20.001, 0.5, (1.53172, 48.8)),
        (73.408, d14, None),
        (-49.333, 1.8, (1.52996, 55.8)),  # 15
        (-722.713, d16, None),
        (-65.372, 3.34, (1.63854, 55.4)),
        (-27.178, 8.97, None),
        (INF, 1.24, (1.51633, 64.1)),
        (INF, 0.4, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12504608B2/example-2")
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
    # From surface 18, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[17:-1])
    )
print(json.dumps(out))
