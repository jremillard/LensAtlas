"""US8203799B2/example-3: zoom lens, 8 elements, 5.98 to 17.298 mm, f/2.96 to 5.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (5.98001, 2.9633, 34.8, 8.47397, 0.80166, 5.38367),
    2: (10.16983, 4.2336, 20.5, 4.20275, 7.59953, 3.00315),
    3: (17.29834, 5.97, 12.4, 0.38726, 13.53954, 1.19075),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 1.374e-03, -7.1504e-06, 2.6514e-08),
    2: (0.0, 2.9661e-04, -2.4559e-05, 2.8487e-07),
    4: (0.0, 8.9788e-04, 1.9516e-05, 9.0737e-07),
    5: (-1.9133, 1.3419e-02, -1.0578e-03, 3.699e-04),
    7: (0.0, -7.9343e-04, -2.5815e-03, 1.2054e-03),
    9: (-0.5997, -2.4657e-03, -1.2729e-03, 4.2326e-04),
    12: (-0.9686, 1.2715e-03, 0.0, 0.0),
    13: (0.0, 2.0349e-03, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-9.3125, 0.8, (1.53071, 55.69)),  # 1
        (-81.6191, 0.8, (1.63387, 23.38)),
        (-13.3905, 0.8, (1.53071, 55.69)),
        (39.3694, d4, None),
        (2.5006, 1.1, (1.53071, 55.69)),  # 5
        (4.5492, 0.15, (1.63387, 23.38)),
        (2.5784, 0.7, None),
        (INF, 0.1, None),  # 8: stop
        (4.9712, 1.0, (1.53071, 55.69)),
        (102.653, d10, None),  # 10
        (-8.5328, 1.2, (1.53071, 55.69)),
        (-4.3793, d12, None),
        (-6.6156, 0.6, (1.53071, 55.69)),
        (21109.3853, 0.3, None),
        (INF, 0.5, (1.51633, 64.14)),  # 15
        (INF, 0.33456, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8203799B2/example-3")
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
