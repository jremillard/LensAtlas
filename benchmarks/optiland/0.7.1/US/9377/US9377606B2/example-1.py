"""US9377606B2/example-1: zoom lens, 14 elements, 10.3 to 17.46 mm, f/4.64 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d10, d21, d23, d26
    1: (10.3, 4.64, 52.92, 17.35, 1.2, 4.85, 35.35),
    2: (13.78, 5.18, 44.69, 7.56, 1.57, 4.48, 42.1),
    3: (17.46, 5.8, 37.98, 1.37, 2.05, 4.0, 48.84),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-0.475949, -3.82851e-05, -7.50548e-08, -2.946e-10, 1.45343e-12, -5.04519e-15),
    26: (0.0, 2.17541e-05, -2.27082e-07, 1.49496e-08, -2.85254e-10, 2.16561e-12),
}  # fmt: skip


def rows(d10, d21, d23, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (65.393, 2.0, (1.7725, 49.6)),  # 1
        (19.774, 0.21, None),
        (19.623, 2.2, (1.52996, 55.8)),
        (12.89, 14.82, None),
        (26.261, 0.9, (1.7725, 49.6)),  # 5
        (11.536, 5.58, None),
        (-18.464, 0.8, (1.59522, 67.7)),
        (344.979, 0.1, None),
        (41.566, 3.39, (1.72047, 34.7)),
        (-30.947, d10, None),  # 10
        (-46.472, 1.11, (1.48749, 70.2)),
        (-29.312, 1.23, None),
        (23.761, 0.8, (1.91082, 35.3)),
        (9.192, 3.37, (1.60342, 38)),
        (-53.118, 2.19, None),  # 15
        (INF, 2.96, None),  # 16: stop
        (-115.956, 0.8, (1.83481, 42.7)),
        (9.582, 3.45, (1.64769, 33.8)),
        (-187.956, 0.15, None),
        (16.818, 4.37, (1.497, 81.5)),  # 20
        (-14.618, d21, None),
        (-51.594, 0.7, (1.91082, 35.3)),
        (59.318, d23, None),
        (192.633, 0.8, (1.91082, 35.3)),
        (14.245, 5.88, (1.58313, 59.4)),  # 25
        (-19.863, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9377606B2/example-1")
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
