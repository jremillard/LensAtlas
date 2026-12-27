"""US7054072B2/table-9: zoom lens, 6 elements, 4.75 to 12.82 mm, f/3.09 to 5.11. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d4, d11
    1: (4.75, 3.09, 9.547, 5.769),
    2: (7.95, 3.89, 3.9, 8.187),
    3: (12.82, 5.11, 0.725, 11.901),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-2.2064, 4.1306e-03, -8.3484e-05, 2.0876e-06, 1.382e-08),
    10: (-1.0, 7.6989e-03, 1.2038e-03, 2.5461e-05, -5.5427e-05),
    11: (-1.0, 1.2474e-02, 1.9681e-03, 6.1522e-05, -4.3647e-05),
}  # fmt: skip


def rows(d4, d11):
    """Surfaces 1 to 13: radius, thickness, (index, Abbe number)."""
    return [
        (39.5169, 1.0, (1.80025, 40.8)),  # 1: stop
        (3.688, 1.654, None),
        (6.6959, 1.248, (1.84666, 23.79)),
        (14.498, d4, None),
        (5.0957, 1.139, (1.618, 63.33)),  # 5
        (7097.599, 0.15, None),
        (3.949, 1.17, (1.618, 63.33)),
        (-47.1643, 0.4, (2.08165, 30.29)),
        (6.0943, 0.571, None),
        (-42.0791, 0.786, (1.67407, 55)),  # 10
        (-26.7331, d11, None),
        (INF, 0.591, (1.5, 64)),
        (INF, 1.05, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7054072B2/table-9")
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
    # From surface 11, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[10:-1])
    )
print(json.dumps(out))
