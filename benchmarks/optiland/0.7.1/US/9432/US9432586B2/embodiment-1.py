"""US9432586B2/embodiment-1: zoom lens, 9 elements, 14.489 to 40.53 mm, f/3.64 to 5.82. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d18
    1: (14.4887, 3.64026, 39.8216, 22.6936, 1.7859, 7.0092, 14.205514),
    2: (24.2326, 5.40784, None, 8.798, 4.6296, 11.9275, 14.194446),
    3: (40.5303, 5.82491, None, 0.5, 8.4459, 20.1892, 14.203328),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-8.34008, 2.26245e-05, 1.19134e-06, -1.88171e-08, 9.45737e-11),
    4: (-0.569352, -2.82932e-06, 1.16528e-06, -2.32669e-08, 1.06535e-10),
    7: (-0.14089, -2.44783e-05, 9.07159e-07, -3.76032e-08, 0.0),
    8: (3.0, 2.48392e-05, 6.51602e-07, -3.95367e-08, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (55.8844, 0.8, (1.8061, 40.7)),  # 1
        (11.5039, 3.4947, None),
        (59.737, 1.4, (1.5436, 56)),
        (21.6676, 1.3223, None),
        (17.8428, 1.9878, (1.84666, 23.8)),  # 5
        (35.5274, d6, None),
        (12.5873, 2.6277, (1.80755, 40.9)),
        (-88.8026, 1.0, None),
        (INF, 1.9458, None),  # 9: stop
        (-38.0964, 0.5, (1.8061, 33.3)),  # 10
        (8.0584, 3.2799, (1.48749, 70.4)),
        (-14.2105, 1.0, None),
        (32.4705, 1.5, (1.6968, 55.5)),
        (997.6465, d14, None),
        (-55.935, 0.6, (1.71736, 29.5)),  # 15
        (16.8376, d16, None),
        (41.5645, 3.4077, (1.90366, 31.3)),
        (-103.1371, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9432586B2/embodiment-1")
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
