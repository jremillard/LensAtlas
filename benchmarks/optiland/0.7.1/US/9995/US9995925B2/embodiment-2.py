"""US9995925B2/embodiment-2: lens with several focus positions, 3 elements, 48 mm, f/13.71.
Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1

POSITIONS = {  # focal length, F-number, half field, d1
    1: (48.0, 13.71, 39.37, 10.0),
    2: (48.0, 13.71, 34.35, 20.0),
    3: (48.0, 13.71, 27.64, 26.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 1.12503e-05, -5.76267e-08, 3.02125e-11, -3.99871e-14, 0.0),
    4: (0.0, -2.53346e-05, 6.67721e-08, -2.27478e-11, 0.0, 0.0),
    6: (0.0, 9.81955e-06, -3.48881e-08, 4.33651e-11, -2.34247e-14, 4.20163e-18),
}  # fmt: skip


def rows(d1):
    """Surfaces 1 to 7: radius, thickness, (index, Abbe number)."""
    return [
        (INF, d1, None),  # 1: stop
        (285.563, 13.05, (1.53156, 55.8)),
        (-26.487, 0.15, None),
        (-34.404, 4.0, (1.6355, 23.9)),
        (-114.385, 1.0, None),  # 5
        (106.685, 17.64, (1.53156, 55.8)),
        (-60.0, 38.67, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9995925B2/embodiment-2")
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
