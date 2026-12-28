"""US10295805B2/table-17: zoom lens, 17 elements, 11.29 to 18.76 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d12, d17, d21, d29
    1: (11.29, 2.8, 52.6, 14.777, 3.874, 7.097, 36.717531),
    2: (14.01, 2.8, 45.3, 8.274, 7.69, 4.599, 40.768658),
    3: (18.76, 2.8, 36.6, 1.617, 11.932, 0.989, 49.295815),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-1.0, 7.372e-06, -6.609e-08, 2.142e-10, -1.228e-12, 1.55e-15),
    23: (0.0, 3.151e-05, -1.891e-07, -1.541e-10, 4.609e-12, 0.0),
    24: (0.0, 3.123e-06, -1.923e-07, -7.272e-11, 3.649e-12, 2.509e-15),
}  # fmt: skip


def rows(d12, d17, d21, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (45.468, 1.91, (1.65, 60.2)),  # 1
        (25.315, 0.18, None),
        (24.421, 3.0, (1.52538, 56.3)),
        (13.087, 5.996, None),
        (23.492, 1.7, (1.82, 46)),  # 5
        (14.448, 8.806, None),
        (-33.696, 1.0, (1.81, 46.5)),
        (17.284, 5.151, (1.54, 46)),
        (173.777, 0.5, None),
        (32.066, 8.236, (1.54, 48.6)),  # 10
        (-18.978, 1.2, (1.804, 46.6)),
        (-36.81, d12, None),
        (34.521, 2.701, (1.85, 26.5)),
        (18.344, 4.86, (1.6, 38.4)),
        (-71.966, 4.8, None),  # 15
        (78.577, 2.58, (1.60342, 38)),
        (-128.192, d17, None),
        (INF, 2.895, None),  # 18: stop
        (-33.829, 1.22, (1.8, 47.3)),
        (20.819, 3.122, (1.85, 23.6)),  # 20
        (117.441, d21, None),
        (24.711, 6.46, (1.497, 81.6)),
        (-27.418, 0.25, None),
        (-115.024, 0.2, (1.52972, 42.7)),
        (-93.537, 1.2, (1.9165, 31.6)),  # 25
        (20.038, 6.754, (1.497, 81.6)),
        (-63.727, 0.15, None),
        (62.748, 5.981, (1.497, 81.6)),
        (-37.225, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10295805B2/table-17")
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
