"""US8314996B2/embodiment-3: zoom lens, 12 elements, 4.96 to 68.6 mm, f/3.36 to 6.09. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d20, d23
    1: (4.96, 3.36, 33.88, 0.8, 16.55, 1.9, 2.57, 5.06),
    2: (16.36, 4.65, 13.33, 10.94, 4.87, 1.84, 4.15, 11.93),
    3: (68.6, 6.09, 3.23, 25.72, 0.47, 2.5, 18.26, 5.75),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-1.06717, 6.59232e-04, 1.99244e-05, -6.18757e-07, 2.60294e-08),
    12: (-1.58528, 6.04929e-05, 3.14605e-06, 4.09286e-06, -3.60415e-07),
    13: (-145.184, -4.52161e-05, 1.30432e-05, 3.34384e-06, -3.15471e-07),
}  # fmt: skip


def rows(d5, d11, d18, d20, d23):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (46.369, 0.9, (1.84666, 23.9)),  # 1
        (27.571, 2.5, (1.43875, 94.9)),
        (559.981, 0.2, None),
        (30.024, 1.95, (1.7725, 49.6)),
        (181.678, d5, None),  # 5
        (1208.784, 1.03, (1.85135, 40.1)),
        (5.93, 2.52, None),
        (-37.45, 0.6, (1.804, 46.6)),
        (24.691, 0.2, None),
        (10.171, 1.0, (2.15, 15)),  # 10
        (18.413, d11, None),
        (7.811, 1.4, (1.58313, 59.4)),
        (-47.243, 0.92, None),
        (INF, 1.48, None),  # 14: stop
        (14.957, 0.6, (1.94595, 18)),  # 15
        (7.736, 0.51, None),
        (30.949, 1.45, (1.60311, 60.6)),
        (-9.935, d18, None),
        (-22.814, 0.5, (1.48749, 70.2)),
        (27.914, d20, None),  # 20
        (14.636, 2.0, (1.6968, 55.5)),
        (-213.155, 0.6, (1.72825, 28.5)),
        (80.738, d23, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 0.9, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8314996B2/embodiment-3")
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
