"""US8432464B2/example-4: zoom lens, 12 elements, 4.52 to 47.51 mm, f/4.19 to 6.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d8, d13, d16, d21, d23
    1: (4.52, 4.19, 43.065, 0.5, 12.01, 4.36, 9.56, 3.13),
    2: (20.66, 5.8, None, 8.37, 4.14, 0.35, 9.04, 7.67),
    3: (47.51, 6.84, None, 11.51, 1.0, 1.8, 1.98, 13.28),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-4.467, 4.03959e-04, -1.70441e-06, 1.72129e-08),
    5: (-3.0, -8.21321e-05, 9.69689e-07, -1.25272e-08),
    6: (1.464, 3.35955e-05, 9.19573e-07, -4.97736e-09),
    9: (0.0, 2.86004e-04, 0.0, 0.0),
    10: (0.0, -7.24011e-04, 3.64235e-06, 0.0),
    15: (0.0, -3.3459e-04, -4.78611e-06, 0.0),
    20: (0.0, -4.11171e-04, 0.0, 0.0),
    21: (0.0, 2.42732e-04, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d13, d16, d21, d23):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (99.518, 0.6, (1.84666, 23.78)),  # 1
        (11.428, 2.7, None),
        (INF, 11.97, (1.84666, 23.78)),
        (INF, 0.2, None),
        (19.605, 3.0, (1.497, 81.54)),  # 5
        (-15.158, 0.2, None),
        (38.855, 2.3, (1.72916, 54.68)),
        (-38.503, d8, None),
        (-13.098, 0.4, (1.80139, 45.45)),
        (6.964, 1.48, None),  # 10
        (-14.105, 0.5, (2.0182, 28.03)),
        (9.045, 1.72, (1.94362, 17.55)),
        (-14.75, d13, None),
        (INF, 0.9, None),  # 14: stop
        (6.851, 1.45, (1.497, 81.54)),  # 15
        (15.699, d16, None),
        (125.536, 3.83, (1.497, 81.54)),
        (-9.42, 0.5, (1.99165, 26.93)),
        (-40.393, 0.2, None),
        (21.383, 2.6, (1.5318, 56)),  # 20
        (-7.973, d21, None),
        (14.105, 1.1, (1.90259, 32.5)),
        (5.168, d23, None),
        (11.884, 2.83, (1.497, 81.6)),
        (-11.931, 0.15, None),  # 25
        (INF, 0.42, (1.5488, 67)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.1)),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8432464B2/example-4")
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 25, with the plates and the glass before the image as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) / 1.51633 + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
