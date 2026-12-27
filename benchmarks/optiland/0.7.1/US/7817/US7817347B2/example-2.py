"""US7817347B2/example-2: zoom lens, 8 elements, 5.1 to 49.26 mm, f/3.35 to 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d3, d8, d13, d15
    1: (5.1, 3.35, 40.57, 0.3, 13.26, 4.26, 5.89),
    2: (14.79, 4.87, None, 9.12, 6.1, 11.86, 5.69),
    3: (49.26, 5.0, None, 22.08, 1.46, 13.69, 3.47),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.43757e-05, -1.3613e-08, 0.0, 0.0),
    4: (0.0, 1.21703e-03, -5.46492e-05, 1.04169e-06, -7.77129e-09),
    5: (0.0, 1.04613e-03, 3.25777e-05, -2.65926e-06, -1.84775e-08),
    8: (0.0, -4.17728e-04, -2.92962e-05, 4.40061e-07, -4.99489e-09),
    10: (0.0, -1.10207e-03, -2.77492e-05, -3.77816e-06, -7.30453e-08),
    11: (0.0, 9.87282e-04, -6.65232e-05, 2.56751e-06, -2.7458e-08),
    13: (0.0, -1.52619e-05, 8.16567e-05, 0.0, 0.0),
    15: (-2.836, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d8, d13, d15):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (21.257, 0.8, (1.94595, 17.98)),  # 1
        (18.209, 3.85, (1.497, 81.54)),
        (-66.917, d3, None),
        (-22.219, 0.8, (1.76802, 49.24)),
        (5.481, 1.89, None),  # 5
        (74.445, 1.6, (1.94595, 17.98)),
        (-23.299, 0.6, (1.76802, 49.24)),
        (215.699, d8, None),
        (INF, 0.3, None),  # 9: stop
        (4.226, 2.35, (1.497, 81.54)),  # 10
        (-16.223, 0.1, None),
        (5.044, 0.7, (2.0017, 20.64)),
        (3.439, d13, None),
        (-21.102, 1.6, (1.51825, 64.14)),
        (-8.879, d15, None),  # 15
        (INF, 0.4, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7817347B2/example-2")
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
    # From surface 15, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[14:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
