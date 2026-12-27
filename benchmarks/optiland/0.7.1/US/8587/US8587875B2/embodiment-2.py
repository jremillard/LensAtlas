"""US8587875B2/embodiment-2: zoom lens, 7 elements, 5.15 to 20.7 mm, f/2.71 to 6.22. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d4, d12, d18
    1: (5.15, 2.71, 38.56, 13.0216, 4.6767, 0.599827),
    2: (10.3, 3.87, None, 4.9599, 10.0409, 0.599673),
    3: (20.7, 6.22, None, 0.9095, 20.8735, 0.599325),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-28.7837, 6.1239e-05, 0.0, 0.0, 0.0),
    2: (-0.8679, 2.4292e-04, 1.1684e-05, -1.3127e-07, 5.0183e-09),
    6: (-0.7172, 1.8073e-04, -1.301e-06, 0.0, 0.0),
    7: (-45.5246, 4.6404e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d12, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (23.3692, 0.9, (1.80139, 45.46)),  # 1
        (4.2913, 2.3, None),
        (7.6279, 1.75, (1.80809, 22.79)),
        (13.1294, d4, None),
        (INF, -0.4, None),  # 5: stop
        (6.212, 1.4, (1.78676, 45.19)),
        (70.7134, 0.1, None),
        (4.856, 1.6, (1.755, 52.29)),
        (INF, 0.4, (2.0033, 28.27)),
        (3.3761, 0.65, None),  # 10
        (20.0864, 1.3, (1.5327, 56.19)),
        (-14.2963, d12, None),
        (19.4357, 1.5, (1.62299, 58.22)),
        (-38.2788, 1.7484, None),
        (INF, 0.21, (1.5168, 64.12)),  # 15
        (INF, 0.5, None),
        (INF, 0.5, (1.5168, 64.12)),
        (INF, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8587875B2/embodiment-2")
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
