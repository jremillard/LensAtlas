"""US8964303B2/example-2: zoom lens, 10 elements, 2.78 to 91.52 mm, f/1.85 to 4.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d15, d18
    1: (2.78, 1.85, 33.61, 0.82, 26.7, 8.02, 7.01),
    2: (27.9, 4.02, 3.23, 21.03, 6.49, 2.56, 12.47),
    3: (91.52, 4.5, 0.99, 25.46, 2.05, 11.75, 3.28),
}

ASPHERES = {  # surface: K, A4
    15: (-1.41708, 1.59187e-04),
}  # fmt: skip


def rows(d5, d11, d15, d18):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (44.286, 1.04, (1.84666, 23.8)),  # 1
        (24.271, 4.28, (1.59282, 68.6)),
        (-520.751, 0.17, None),
        (22.2, 2.35, (1.72, 50.2)),
        (52.927, d5, None),  # 5
        (69.186, 0.6, (1.883, 40.8)),
        (4.883, 2.97, None),
        (-19.056, 0.62, (1.83481, 42.7)),
        (13.765, 0.17, None),
        (10.172, 1.65, (1.95906, 17.5)),  # 10
        (62.913, d11, None),
        (INF, 0.75, None),  # 12: stop
        (11.903, 1.32, (2.10205, 16.8)),
        (9.765, 2.27, (1.55332, 71.7)),
        (-33.145, d15, None),  # 15
        (9.123, 0.6, (1.91082, 35.3)),
        (5.803, 2.6, (1.497, 81.5)),
        (-18.83, d18, None),
        (INF, 1.63, (1.51633, 64.1)),
        (INF, 1.0, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8964303B2/example-2")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 18, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[17:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
