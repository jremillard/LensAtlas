"""US7920334B2/example-4: zoom lens, 7 elements, 5.15 to 19.4 mm, f/2.78 to 5.83. Optiland 0.7.1.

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
    1: (5.15, 2.78, 38.49, 15.33659, 4.80184, 0.604618),
    2: (10.1, 3.84, None, 5.70537, 9.7419, 0.608863),
    3: (19.4, 5.83, None, 0.9018, 19.02324, 0.620545),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.8687, 2.2915e-04, 3.9247e-06, -8.395e-08, 8.0329e-10),
    6: (-1.6468, 5.5254e-04, -4.1667e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d12, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (52.1848, 1.2, (1.8208, 42.71)),  # 1
        (4.8368, 2.15, None),
        (9.2127, 2.0, (1.84666, 23.78)),
        (23.1214, d4, None),
        (INF, -0.4, None),  # 5: stop
        (6.4056, 1.5, (1.76802, 49.23)),
        (INF, 0.1, None),
        (4.9076, 1.5, (1.67, 57.36)),
        (-41.4948, 0.4, (1.90366, 31.31)),
        (3.4963, 0.65, None),  # 10
        (176.4834, 1.35, (1.49782, 82.56)),
        (-11.8352, d12, None),
        (15.0, 1.5, (1.603, 65.47)),
        (-158.5718, 1.83168, None),
        (INF, 0.25, (1.5168, 64.12)),  # 15
        (INF, 0.5, None),
        (INF, 0.5, (1.5168, 64.12)),
        (INF, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7920334B2/example-4")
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
