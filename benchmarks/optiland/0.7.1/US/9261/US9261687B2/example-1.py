"""US9261687B2/example-1: zoom lens, 6 elements, 10 to 11.98 mm, f/2.4 to 2.68. Optiland 0.7.1.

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
    1: (10.0, 2.4, 23.571, 10.917, 0.430229),
    2: (10.99, 2.54, 20.34, 11.613, 0.415334),
    3: (11.98, 2.68, 17.647, 12.31, 0.398132),
}

ASPHERES = {  # surface: K, A4, A5, ... A10
    1: (-1.0, 3.105476e-04, -1.068407e-05, -9.625388e-07, 1.768073e-07, -1.405181e-08, 5.664081e-10, -4.305602e-12),
    2: (-1.0, 3.606347e-04, -3.472355e-05, 4.084009e-06, -2.783896e-07, 3.052325e-09, 3.735244e-10, 9.564358e-12),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 14: radius, thickness, (index, Abbe number)."""
    return [
        (-17.534, 2.729, (1.491, 57.58)),  # 1: stop
        (-18.484, 1.405, None),
        (-62.191, 1.092, (1.58913, 61.14)),
        (18.471, d4, None),
        (25.493, 3.224, (1.62299, 58.16)),  # 5
        (-53.442, 0.272, None),
        (11.368, 3.411, (1.7725, 49.6)),
        (33.466, 2.971, None),
        (-26.923, 2.388, (1.80518, 25.42)),
        (8.248, 0.645, None),  # 10
        (16.358, 3.412, (1.7725, 49.6)),
        (-13.212, d12, None),
        (INF, 0.716, (1.51633, 64.14)),
        (INF, d14, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9261687B2/example-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
