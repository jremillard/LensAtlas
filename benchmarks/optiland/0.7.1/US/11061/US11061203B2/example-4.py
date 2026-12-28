"""US11061203B2/example-4: zoom lens, 13 elements, 12.35 to 49.4 mm, f/1.75 to 4.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d15, d18, d23, d25
    1: (12.35, 1.75, 41.04, 46.75, 1.34, 1.66, 10.69, 1.5),
    2: (24.78, 2.8, 23.46, 24.85, 12.33, 19.52, 2.73, 2.5),
    3: (49.4, 4.3, 12.28, 2.95, 35.03, 18.99, 2.73, 2.24),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, -1.66569e-05, -1.28563e-08, -5.41482e-10, 3.44305e-12, -1.06396e-14),
    9: (0.0, -6.10487e-06, -1.14451e-08, -4.3786e-10, 2.76154e-12, -8.14534e-15),
}  # fmt: skip


def rows(d6, d15, d18, d23, d25):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (107.43, 2.0, (1.83481, 42.7)),  # 1
        (20.329, 12.15, None),
        (-56.059, 1.5, (1.48749, 70.2)),
        (99.972, 1.25, None),
        (52.095, 3.18, (1.89286, 20.4)),  # 5
        (158.838, d6, None),
        (INF, 0.7, None),  # 7: stop
        (47.544, 6.25, (1.58313, 59.4)),
        (-70.35, 4.0, None),
        (26.719, 4.89, (1.497, 81.5)),  # 10
        (-71.207, 1.6, None),
        (130.892, 0.9, (1.90366, 31.3)),
        (21.914, 1.79, None),
        (55.244, 2.91, (1.497, 81.5)),
        (-39.195, d15, None),  # 15
        (-33.133, 0.8, (1.497, 81.5)),
        (47.935, 2.44, (1.68893, 31.1)),
        (116.359, d18, None),
        (32.66, 6.38, (1.83481, 42.7)),
        (-60.13, 1.2, (1.68893, 31.1)),  # 20
        (21.586, 1.09, None),
        (26.117, 5.17, (1.497, 81.5)),
        (-40.854, d23, None),
        (-26.074, 1.0, (1.497, 81.5)),
        (-110.316, d25, None),  # 25
        (INF, 1.2, (1.51633, 64.1)),
        (INF, 4.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11061203B2/example-4")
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
