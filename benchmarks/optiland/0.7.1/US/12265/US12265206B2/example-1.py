"""US12265206B2/example-1: zoom lens, 10 elements, 4.92 to 24.12 mm, f/2.1 to 5.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d17
    1: (4.92, 2.1, 42.5, 15.65, 0.4),
    2: (14.52, 3.7, None, 2.94, 8.05),
    3: (24.12, 5.3, None, 0.35, 15.7),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.41581e-04, 3.63957e-07, 5.61312e-08, -1.34655e-10),
    8: (0.0, -4.57301e-04, -2.56965e-05, -1.44572e-06, 1.59999e-08),
    9: (0.0, 7.93148e-05, 1.13199e-06, -2.68201e-06, 1.77107e-07),
}  # fmt: skip


def rows(d6, d17):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (-122.971, 1.28, (2.0509, 26.9)),  # 1
        (-28.596, 0.6, (1.88202, 37.2)),
        (11.584, 2.34, None),
        (-35.401, 0.45, (1.497, 81.5)),
        (8.913, 1.95, (2.0509, 26.9)),  # 5
        (22.143, d6, None),
        (INF, 0.3, None),  # 7: stop
        (10.057, 1.7, (1.6935, 53.2)),
        (18.337, 0.15, None),
        (7.324, 3.59, (1.497, 81.5)),  # 10
        (-6.912, 0.16, None),
        (-25.494, 0.45, (1.92286, 18.9)),
        (32.635, 1.64, None),
        (13.158, 2.74, (1.85478, 24.8)),
        (-401.405, 0.97, None),  # 15
        (-4.552, 0.45, (1.90366, 31.3)),
        (-13.043, d17, None),
        (32.993, 1.08, (1.95906, 17.5)),
        (-118.561, 0.9, None),
        (INF, 0.5, (1.52, 61.4)),  # 20
        (INF, 2.12, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12265206B2/example-1")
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
