"""US11061203B2/example-3: zoom lens, 12 elements, 12 to 46.83 mm, f/1.75 to 4.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d15, d17, d22
    1: (12.0, 1.75, 41.84, 49.25, 2.84, 3.45, 7.85),
    2: (23.11, 2.92, 24.94, 26.25, 11.75, 22.79, 2.6),
    3: (46.83, 4.09, 12.93, 3.25, 41.36, 16.18, 2.6),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.34389, -9.03806e-06, -2.30086e-09, 0.0, 0.0, 0.0),
    9: (-0.245855, 2.77086e-07, -1.22769e-08, 1.35106e-10, -7.26658e-13, 1.49286e-15),
}  # fmt: skip


def rows(d6, d15, d17, d22):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (130.772, 2.0, (1.83481, 42.7)),  # 1
        (19.945, 13.31, None),
        (-38.918, 1.5, (1.48749, 70.2)),
        (395.016, 0.7, None),
        (58.222, 2.5, (1.89286, 20.4)),  # 5
        (225.656, d6, None),
        (INF, 1.49, None),  # 7: stop
        (66.349, 5.8, (1.58313, 59.4)),
        (-44.241, 0.81, None),
        (18.717, 6.0, (1.497, 81.5)),  # 10
        (181.863, 1.0, (1.51742, 52.4)),
        (17.32, 5.32, None),
        (70.897, 0.9, (1.90366, 31.3)),
        (23.983, 5.8, (1.497, 81.5)),
        (-29.976, d15, None),  # 15
        (-49.057, 0.8, (1.497, 81.5)),
        (61.321, d17, None),
        (24.244, 6.8, (1.83481, 42.7)),
        (215.169, 1.2, (1.68893, 31.1)),
        (17.656, 1.73, None),  # 20
        (25.47, 7.3, (1.497, 81.5)),
        (-65.351, d22, None),
        (INF, 1.2, (1.51633, 64.1)),
        (INF, 5.35, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11061203B2/example-3")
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
