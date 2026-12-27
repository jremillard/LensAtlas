"""US9880374B2/embodiment-4: zoom lens, 18 elements, 71.806 to 195.372 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d5, d7, d14, d24, d27, d33
    1: (71.806, 4.12, 16.401, 7.218, 13.623, 33.673, 2.579, 14.852, 45.849),
    2: (119.996, 4.12, None, 17.697, 20.629, 16.188, 7.812, 14.169, 41.299),
    3: (195.372, 4.12, None, 24.184, 28.383, 1.947, 11.844, 13.51, 37.926),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    21: (0.0, -6.8057e-06, -2.8145e-09, 3.4424e-12, 1.4222e-14),
    22: (0.0, 3.6351e-06, -4.9846e-09, -7.9971e-12, 5.7322e-14),
}  # fmt: skip


def rows(d5, d7, d14, d24, d27, d33):
    """Surfaces 1 to 35: radius, thickness, (index, Abbe number)."""
    return [
        (138.28, 2.0, (1.9229, 20.88)),  # 1
        (84.483, 7.265, (1.497, 81.61)),
        (-318.936, 0.2, None),
        (79.568, 4.528, (1.437, 95.1)),
        (208.64, d5, None),  # 5
        (191.967, 3.0, (1.9229, 20.88)),
        (606.119, d7, None),
        (2036.537, 1.2, (1.8042, 46.5)),
        (40.219, 2.619, None),
        (-115.663, 1.2, (1.881, 40.14)),  # 10
        (25.723, 5.038, (1.9212, 23.96)),
        (-200.398, 1.523, None),
        (-42.347, 1.2, (1.881, 40.14)),
        (-151.512, d14, None),
        (46.916, 3.821, (2.001, 29.13)),  # 15
        (-762.265, 3.658, None),
        (INF, 2.495, None),  # 17: stop
        (38.658, 5.601, (1.5688, 56.04)),
        (-46.05, 1.5, (1.9212, 23.96)),
        (36.713, 2.934, None),  # 20
        (34.325, 5.651, (1.4971, 81.56)),
        (-44.217, 0.2, None),
        (61.603, 1.635, (2.0006, 25.46)),
        (126.458, d24, None),
        (-204.037, 2.564, (1.9212, 23.96)),  # 25
        (-27.306, 1.0, (2.001, 29.13)),
        (33.79, d27, None),
        (84.173, 7.128, (1.5688, 56.04)),
        (-34.167, 0.386, None),
        (103.74, 3.198, (1.8467, 23.78)),  # 30
        (-110.128, 5.662, None),
        (-48.081, 1.5, (1.8348, 42.72)),
        (55.096, d33, None),
        (INF, 2.5, (1.5168, 64.2)),
        (INF, 1.0, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9880374B2/embodiment-4")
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
    # From surface 33, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[32:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
