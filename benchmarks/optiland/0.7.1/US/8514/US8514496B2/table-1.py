"""US8514496B2/table-1: zoom lens, 14 elements, 18.6 to 131.23 mm, f/3.6 to 5.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d14, d21, d26
    1: (18.6, 3.6, 38.41, 2.232, 18.246, 6.787, 38.864712),
    2: (69.9, 5.19, 11.21, 32.046, 5.844, 2.443, 63.211372),
    3: (131.23, 5.79, 6.06, 43.221, 1.29, 2.0, 72.37722),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 2.513e-05, -9.914e-08, 4.454e-10, -9.618e-13),
    26: (0.0, 3.671e-05, 3.789e-08, 7.307e-10, 0.0),
}  # fmt: skip


def rows(d5, d14, d21, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (110.234, 1.8, (1.80518, 25.5)),  # 1
        (56.449, 8.305, (1.48749, 70.4)),
        (-720.37, 0.15, None),
        (48.733, 5.258, (1.6968, 55.5)),
        (155.193, d5, None),  # 5
        (156.101, 0.2, (1.52972, 42.7)),
        (129.644, 1.25, (1.83481, 42.7)),
        (12.172, 5.585, None),
        (-33.583, 1.34, (1.83481, 42.7)),
        (49.0, 0.515, None),  # 10
        (29.705, 3.641, (1.84666, 23.8)),
        (-29.705, 0.712, None),
        (-20.403, 1.25, (1.7725, 49.6)),
        (-115.732, d14, None),
        (INF, 0.5, None),  # 15: stop
        (51.303, 2.349, (1.48749, 70.4)),
        (-51.303, 0.566, None),
        (23.522, 3.301, (1.48749, 70.4)),
        (-653.902, 0.98, None),
        (-34.497, 1.3, (1.70154, 41.2)),  # 20
        (860.468, d21, None),
        (25.162, 3.881, (1.497, 81.6)),
        (-40.887, 1.858, None),
        (-2060.077, 2.014, (1.8045, 39.6)),
        (14.881, 5.0, (1.58636, 60.9)),  # 25
        (-78.231, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8514496B2/table-1")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
