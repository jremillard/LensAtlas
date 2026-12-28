"""US8665528B2/example-1: zoom lens, 6 elements, 4.18 to 16.43 mm, f/2.88 to 6.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d14
    1: (4.18, 2.88, 39.18, 13.09, 4.09, 3.45, 0.500421),
    2: (10.32, 5.14, 20.58, 3.02, 11.56, 3.49, 0.500708),
    3: (16.43, 6.08, 13.27, 0.46, 19.03, 3.54, 0.508909),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.12757, 5.22323e-04, 7.48195e-06, -3.17601e-07, 1.1417e-08, -1.72097e-10, 6.97497e-13),
    5: (-0.953205, 5.79473e-04, -6.57755e-06, 1.61607e-06, 0.0, 0.0, 0.0),
    8: (-21.4952, 2.90082e-03, -9.59881e-05, -3.0503e-05, 0.0, 0.0, 0.0),
    9: (-0.162937, -1.02222e-03, 1.72899e-04, -5.30654e-05, 0.0, 0.0, 0.0),
    11: (26.7092, 7.51691e-04, -1.69912e-05, 1.21998e-06, 1.06676e-10, 2.56854e-10, 0.0),
    12: (-51.9998, 5.51747e-04, 6.35788e-06, 6.77639e-07, 2.81985e-09, 9.35952e-10, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius, thickness, (index, Abbe number)."""
    return [
        (100.506, 0.7, (1.883, 40.8)),  # 1
        (5.1, 2.22, None),
        (8.741, 2.2, (2.14352, 17.8)),
        (13.045, d4, None),
        (4.726, 2.11, (1.85135, 40.1)),  # 5
        (-241.727, 0.68, (1.80518, 25.5)),
        (3.756, 0.62, None),
        (8.916, 1.3, (1.55332, 71.7)),
        (-9.327, 0.46, None),
        (INF, d10, None),  # 10: stop
        (33.968, 1.4, (1.58313, 59.5)),
        (-21.711, d12, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, d14, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8665528B2/example-1")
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
