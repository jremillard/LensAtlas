"""US8004772B2/table-68: zoom lens, 7 elements, 4.304 to 23.994 mm, f/2.92 to 7.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13, d15
    1: (4.3036, 2.92255, 43.8656, 11.44, 0.9832, 4.5442, 1.050739),
    2: (10.4658, 5.16214, None, 3.5088, 10.2556, 2.6796, 1.061243),
    3: (23.9944, 7.21745, None, 0.15, 26.1962, 1.3884, 1.017529),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.44936e-04, -4.544e-06, 5.72566e-08, 0.0),
    2: (-1.4888, 1.58237e-03, 2.31084e-06, -5.39884e-07, 4.21354e-08),
    5: (-0.435869, -7.86886e-05, -3.25838e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (132.954, 1.35, (1.883, 40.8)),  # 1
        (4.687, 1.468, None),
        (6.819, 1.6, (1.92287, 18.9)),
        (11.042, d4, None),
        (4.17, 2.0, (1.77632, 52.6)),  # 5
        (10.887, 0.5, (1.64619, 31.8)),
        (3.663, 0.48, None),
        (8.276, 0.5, (1.76287, 27.7)),
        (4.018, 2.0, (1.60281, 56)),
        (-11.076, 0.3, None),  # 10
        (INF, d11, None),  # 11: stop
        (-90.896, 1.6, (1.60311, 60.6)),
        (-17.486, d13, None),
        (INF, 1.4, (1.51633, 64.1)),
        (INF, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8004772B2/table-68")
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
