"""US8004772B2/table-56: zoom lens, 6 elements, 5.201 to 29.507 mm, f/3.08 to 7.77. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d16
    1: (5.201, 3.08108, 37.3653, 13.9022, 2.636, 4.816, 0.415767),
    2: (12.0508, 5.36923, None, 5.5477, 13.4442, 2.256, 0.341158),
    3: (29.5073, 7.77372, None, 0.2, 31.5289, 2.6861, 0.366206),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.02588, 1.00837e-03, -1.35772e-05, -2.98948e-06, 2.92183e-07, -9.57272e-09, 1.06236e-10),
    3: (0.0, 3.49391e-04, -3.31939e-06, -2.26288e-06, 1.85846e-07, -5.62099e-09, 5.85455e-11),
    5: (-0.228466, -3.11847e-04, -9.62733e-06, -9.01185e-08, 1.56445e-08, 0.0, 0.0),
    11: (0.0, -8.40972e-04, 8.55587e-05, -5.50326e-06, 9.49363e-08, 1.9204e-09, 0.0),
    12: (0.0, -8.48616e-04, 5.97906e-05, -1.72782e-06, -1.09232e-07, 5.79395e-09, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d16):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (35.42244, 1.06, (1.8528, 39)),  # 1
        (5.32451, 1.504, None),
        (8.65227, 1.75, (1.99537, 20.7)),
        (14.381, d4, None),
        (4.27762, 2.5, (1.80359, 40.8)),  # 5
        (-494.4294, 0.4, (1.80518, 25.5)),
        (3.70655, 0.4769, None),
        (17.62745, 1.1441, (1.7725, 49.6)),
        (-16.77307, 0.3, None),
        (INF, d10, None),  # 10: stop
        (46.41221, 1.334, (1.68863, 52.8)),
        (-19.53072, d12, None),
        (INF, 0.28, (1.5168, 64.2)),
        (INF, 0.5, None),
        (INF, 0.5, (1.5168, 64.2)),  # 15
        (INF, d16, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8004772B2/table-56")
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
