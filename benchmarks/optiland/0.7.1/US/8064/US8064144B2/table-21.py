"""US8064144B2/table-21: zoom lens, 12 elements, 4.753 to 83.98 mm, f/2.92 to 5.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d18, d21, d23
    1: (4.7532, 2.92135, 38.6042, 0.6, 26.7016, 6.5447, 6.0094, 1.177248),
    2: (32.997, 3.38151, None, 21.7525, 3.2299, 4.4121, 12.8395, 0.873767),
    3: (83.9796, 5.08174, None, 26.3849, 2.1, 25.5257, 3.4581, 0.896577),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 2.01937e-04, -2.56319e-06, 1.52224e-08, -3.89292e-11),
    7: (0.0, 2.05664e-04, 2.06908e-06, 4.49468e-08, -1.25683e-09),
    14: (0.0, -1.72554e-04, 1.33674e-06, -2.02892e-07, 7.52576e-09),
    19: (0.0, -1.62255e-05, 6.87596e-07, -4.80109e-09, 0.0),
}  # fmt: skip


def rows(d5, d12, d18, d21, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (45.58027, 0.2988, (1.84666, 23.8)),  # 1
        (29.13959, 4.6403, (1.497, 81.6)),
        (3144.16519, 0.15, None),
        (26.07049, 3.1547, (1.725, 54)),
        (64.13617, d5, None),  # 5
        (113.44694, 1.4, (1.8047, 41)),
        (6.91788, 5.0143, None),
        (-14.58562, 0.3, (1.71891, 54.3)),
        (50.43219, 0.3064, None),
        (20.56042, 1.7788, (1.847, 23.8)),  # 10
        (-25.90405, 0.55, (1.725, 54)),
        (-284.10307, d12, None),
        (INF, 1.2, None),  # 13: stop
        (10.21465, 2.8765, (1.5905, 61.9)),
        (-29.79241, 2.196, None),  # 15
        (10.32052, 1.1195, (1.66979, 56.9)),
        (-41.9403, 0.4492, (1.71166, 31.8)),
        (6.68552, d18, None),
        (14.65464, 2.8874, (1.60602, 57.4)),
        (-16.44133, 0.5498, (1.84704, 23.8)),  # 20
        (-37.86003, d21, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8064144B2/table-21")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
