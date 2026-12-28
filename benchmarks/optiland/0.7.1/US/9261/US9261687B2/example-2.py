"""US9261687B2/example-2: zoom lens, 6 elements, 10 to 11.98 mm, f/2.4 to 2.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d4, d12, d14
    1: (10.0, 2.4, 23.33, 10.914, 0.429632),
    2: (10.99, 2.54, 20.097, 11.602, 0.414272),
    3: (11.98, 2.68, 17.403, 12.29, 0.397425),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.498982e-04, -6.695187e-07, 1.763736e-09, 2.084136e-12),
    2: (0.0, 2.515328e-04, -3.943301e-07, -7.688987e-10, 2.038361e-11),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 14: radius, thickness, (index, Abbe number)."""
    return [
        (-19.244, 2.729, (1.49023, 57.45)),  # 1: stop
        (-20.395, 1.464, None),
        (-72.5, 1.091, (1.62041, 60.29)),
        (19.092, d4, None),
        (25.204, 3.411, (1.71299, 53.87)),  # 5
        (-80.731, 0.273, None),
        (11.628, 3.411, (1.7725, 49.6)),
        (36.068, 2.803, None),
        (-26.332, 2.387, (1.80518, 25.42)),
        (8.293, 0.656, None),  # 10
        (16.739, 3.41, (1.7725, 49.6)),
        (-12.876, d12, None),
        (INF, 0.716, (1.51633, 64.14)),
        (INF, d14, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9261687B2/example-2")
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
    # From surface 12, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[11:-1])
    )
print(json.dumps(out))
