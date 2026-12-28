"""US11073684B2/data-3: zoom lens, 11 elements, 18.57 to 53.41 mm, f/4.12 to 5.71. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d12, d14, d21
    1: (18.57, 4.12, 36.34, 0.92, 21.93, 4.07, 2.21, 1.29),
    2: (34.92, 4.93, 21.36, 16.52, 8.73, 4.14, 2.14, 11.18),
    3: (53.41, 5.71, 14.35, 26.85, 3.4, 4.63, 1.65, 19.69),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    21: (0.0, 1.61053e-04, 7.9223e-07, 1.89252e-08, -2.39009e-10, 3.7686e-12),
}  # fmt: skip


def rows(d3, d9, d12, d14, d21):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (46.149, 1.6, (1.80518, 25.4)),  # 1
        (35.132, 6.92, (1.60311, 60.6)),
        (266.045, d3, None),
        (38.823, 1.0, (1.91082, 35.3)),
        (11.173, 6.6, None),  # 5
        (-54.453, 0.85, (1.6968, 55.5)),
        (24.324, 0.21, None),
        (19.094, 3.98, (1.85478, 24.8)),
        (532.538, d9, None),
        (INF, 2.75, None),  # 10: stop
        (387.889, 1.51, (1.48749, 70.2)),
        (-32.737, d12, None),
        (-23.815, 0.68, (1.7725, 49.6)),
        (-547.091, d14, None),
        (14.949, 4.35, (1.59522, 67.7)),  # 15
        (-65.249, 0.2, None),
        (18.168, 4.0, (1.72, 50.2)),
        (-29.9, 0.65, (1.91082, 35.3)),
        (17.833, 1.22, None),
        (54.0, 1.7, (1.5311, 55.9)),  # 20
        (-153.32, d21, None),
        (INF, 35.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11073684B2/data-3")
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
