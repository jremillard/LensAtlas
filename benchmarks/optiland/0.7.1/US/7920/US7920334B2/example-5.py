"""US7920334B2/example-5: zoom lens, 7 elements, 5.15 to 19.4 mm, f/2.8 to 5.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d12, d18
    1: (5.15, 2.8, 38.5, 15.12029, 4.52584, 0.599713),
    2: (9.3, 3.7, None, 6.48245, 8.64726, 0.599494),
    3: (19.4, 5.92, None, 0.9018, 18.67769, 0.598749),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-2.1324, 1.5232e-03, -1.8557e-05, 2.4979e-07, -1.3691e-09),
    6: (-1.7302, 8.1944e-04, -1.4812e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d12, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (56.9854, 1.2, (1.80139, 45.46)),  # 1
        (4.8951, 2.37, None),
        (9.6794, 1.85, (1.84666, 23.78)),
        (22.8417, d4, None),
        (INF, -0.4, None),  # 5: stop
        (5.6486, 1.5, (1.76802, 49.23)),
        (-346.7867, 0.1, None),
        (5.6601, 1.5, (1.6779, 55.43)),
        (-19.1076, 0.4, (1.90366, 31.31)),
        (3.4949, 0.65, None),  # 10
        (65.9223, 1.35, (1.456, 91.2)),
        (-11.7175, d12, None),
        (14.5, 1.55, (1.51742, 52.32)),
        (-67.1976, 1.78512, None),
        (INF, 0.25, (1.5168, 64.12)),  # 15
        (INF, 0.5, None),
        (INF, 0.5, (1.5168, 64.12)),
        (INF, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7920334B2/example-5")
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
