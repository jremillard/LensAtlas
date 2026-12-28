"""US8792047B2/example-8: zoom lens, 13 elements, 4.42 to 140 mm, f/3.5 to 5.98. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d20, d22, d25
    1: (4.42, 3.5, 37.01, 0.78, 29.21, 10.34, 2.18, 3.32, 8.22),
    2: (13.4, 4.2, 16.13, 11.82, 12.36, 0.99, 5.53, 4.42, 13.88),
    3: (140.0, 5.98, 1.59, 54.64, 0.99, 0.45, 7.62, 19.39, 6.08),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.235062, -2.53973e-05, 1.44411e-07, 3.99784e-09, 2.62605e-10),
    14: (-115.907, 1.05998e-04, 2.39812e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d20, d22, d25):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (102.198, 1.65, (1.8061, 33.3)),  # 1
        (43.523, 4.27, (1.497, 81.5)),
        (-479.207, 0.18, None),
        (43.25, 3.23, (1.60311, 60.6)),
        (269.552, d5, None),  # 5
        (148.149, 0.85, (1.883, 40.8)),
        (8.622, 4.51, None),
        (-30.162, 0.7, (1.7725, 49.6)),
        (29.416, 0.2, None),
        (17.772, 2.04, (1.92286, 18.9)),  # 10
        (153.705, d11, None),
        (INF, d12, None),  # 12: stop
        (9.42, 2.77, (1.55332, 71.7)),
        (-114.449, 1.96, None),
        (47.072, 0.6, (1.64769, 33.8)),  # 15
        (9.324, 0.35, None),
        (14.499, 0.7, (1.84666, 23.9)),
        (11.939, 1.88, (1.51633, 64.1)),
        (-21.144, 0.3, None),
        (INF, d20, None),  # 20
        (74.328, 0.7, (1.48749, 70.2)),
        (13.662, d22, None),
        (17.336, 2.09, (1.83481, 42.7)),
        (-66.281, 0.6, (1.94595, 18)),
        (112.658, d25, None),  # 25
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8792047B2/example-8")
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
