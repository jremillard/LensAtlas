"""US7920334B2/example-2: zoom lens, 7 elements, 5.15 to 19.4 mm, f/2.8 to 6.02. Optiland 0.7.1.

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
    1: (5.15, 2.8, 38.5, 13.97549, 4.95223, 0.599825),
    2: (9.3, 3.73, None, 6.03311, 9.3449, 0.599682),
    3: (19.4, 6.02, None, 0.9018, 20.03549, 0.599106),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.8771, 2.2015e-04, 4.9684e-06, -1.7078e-07, 2.6585e-09),
    6: (-0.9255, 2.6933e-04, 4.006e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d12, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (43.1896, 1.2, (1.864, 40.58)),  # 1
        (4.8257, 2.4, None),
        (9.725, 1.7, (1.92286, 20.88)),
        (21.35, d4, None),
        (INF, -0.4, None),  # 5: stop
        (6.0386, 1.4, (1.79668, 45.34)),
        (40.05, 0.1, None),
        (5.1698, 1.55, (1.755, 52.29)),
        (20703.652, 0.4, (2.0033, 28.27)),
        (3.5377, 0.6, None),  # 10
        (21.6274, 1.35, (1.48749, 70.45)),
        (-11.5997, d12, None),
        (15.873, 1.45, (1.603, 65.47)),
        (-127.5792, 1.99866, None),
        (INF, 0.25, (1.5168, 64.12)),  # 15
        (INF, 0.5, None),
        (INF, 0.5, (1.5168, 64.12)),
        (INF, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7920334B2/example-2")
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
