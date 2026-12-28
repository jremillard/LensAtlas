"""US12174356B2/table-8: zoom lens, 6 elements, 24.5 to 35.5 mm, f/9.41 to 11. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d11, d13
    1: (24.5, 9.41, 26.84, 28.8, 1.5, 36.7),
    2: (26.73, 9.73, 27.07, 24.69, 1.52, 38.07),
    3: (35.5, 11.0, 21.05, 13.57, 1.59, 43.53),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.68514e-07, 3.76986e-08, -7.83455e-10, 4.73817e-12),
    13: (0.0, 1.28808e-04, -1.62031e-05, 3.98366e-06, -2.76591e-07),
}  # fmt: skip


def rows(d6, d11, d13):
    """Surfaces 1 to 13: radius, thickness, (index, Abbe number)."""
    return [
        (26.077, 1.0, (1.48749, 70.2)),  # 1
        (11.855, 6.1, None),
        (-46.388, 1.7, (1.5311, 55.9)),
        (66.382, 0.4, None),
        (18.651, 2.51, (1.51742, 52.4)),  # 5
        (49.111, d6, None),
        (INF, 1.0, None),  # 7: stop
        (38.354, 1.54, (1.497, 81.5)),
        (-53.188, 1.47, None),
        (8.415, 1.67, (1.56732, 42.8)),  # 10
        (27.462, d11, None),
        (15.014, 0.6, (1.82115, 24.1)),
        (7.963, d13, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12174356B2/table-8")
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
