"""US9625686B2/example-3: zoom lens, 15 elements, 10.3 to 97 mm, f/3.5 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d13, d22, d27
    1: (10.3, 3.5, 39.855, 2.319, 19.087, 6.245, 14.013251),
    2: (50.0, 5.2, None, 39.217, 5.422, 3.394, 36.640973),
    3: (97.0, 5.6, None, 52.463, 2.4, 3.481, 44.300608),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.28e-05, 5.16e-08, -8.45e-10, 2.36e-11),
    23: (0.0, -5.71e-05, 2.7e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d22, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (167.891, 1.6, (1.95, 29.37)),  # 1
        (69.549, 5.925, (1.49782, 82.51)),
        (-183.905, 0.1, None),
        (56.184, 4.388, (1.729157, 54.66)),
        (198.836, d5, None),  # 5
        (41.829, 1.2, (1.882997, 40.76)),
        (8.946, 3.756, None),
        (-17.431, 1.2, (1.864742, 41.92)),
        (38.456, 0.1, None),
        (20.545, 3.705, (1.84666, 23.78)),  # 10
        (-15.937, 0.629, None),
        (-11.749, 1.2, (1.882997, 40.76)),
        (-35.044, d13, None),
        (24.738, 2.73, (1.754999, 52.31)),
        (-36.975, 0.5, None),  # 15
        (INF, 1.6, None),  # 16: stop
        (14.497, 3.278, (1.49782, 82.51)),
        (-19.591, 1.2, (1.851149, 25.12)),
        (97.099, 2.184, None),
        (-105.628, 1.2, (1.875733, 41.21)),  # 20
        (8.299, 2.78, (1.93996, 33.32)),
        (26.001, d22, None),
        (20.461, 3.205, (1.49782, 82.51)),
        (-22.765, 0.1, None),
        (175.793, 3.93, (1.616359, 38.32)),  # 25
        (-9.172, 1.2, (1.883682, 40.65)),
        (-65.712, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9625686B2/example-3")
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
