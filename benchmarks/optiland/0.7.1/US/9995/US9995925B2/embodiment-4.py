"""US9995925B2/embodiment-4: lens with several focus positions, 3 elements, 70.11 mm, f/20.03.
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
    1: (70.11, 20.03, 46.36, 10.0),
    2: (70.11, 20.03, 40.61, 20.0),
    3: (70.11, 20.03, 37.69, 26.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -2.81779e-06, 4.52965e-09, -5.27046e-12, 3.29024e-15, -8.52182e-19),
}  # fmt: skip


def rows(d1):
    """Surfaces 1 to 7: radius, thickness, (index, Abbe number)."""
    return [
        (INF, d1, None),  # 1: stop
        (595.264, 12.88, (1.854, 40.4)),
        (-60.287, 2.0, None),
        (-51.894, 4.0, (1.92286, 18.9)),
        (-151.971, 1.92, None),  # 5
        (-145.86, 13.04, (1.85135, 40.1)),
        (-52.632, 67.56, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9995925B2/embodiment-4")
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
