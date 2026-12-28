"""US9804369B2/embodiment-5: zoom lens, 14 elements, 4.85 to 116.09 mm, f/1.65 to 4. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d20, d25
    1: (4.85, 1.65, 33.81, 0.6, 27.19, 10.82, 7.73),
    2: (39.12, 3.49, 4.75, 21.55, 6.24, 3.77, 14.78),
    3: (116.09, 4.0, 1.6, 26.79, 1.0, 16.55, 2.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (91.3879, -1.22707e-03, 3.20881e-05, -3.80905e-07, -1.69004e-08),
    11: (-23.2309, -1.4206e-03, 3.44555e-05, -7.89692e-07, -5.23523e-09),
    16: (-0.43869, -4.08007e-05, 7.92561e-08, 4.38561e-09, -7.57322e-11),
    17: (12.3404, 9.72088e-05, 1.63501e-07, -2.03402e-09, -1.33408e-11),
}  # fmt: skip


def rows(d7, d14, d20, d25):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (56.799, 1.25, (1.84666, 23.8)),  # 1
        (34.251, 5.31, (1.497, 81.5)),
        (279.634, 0.15, None),
        (36.185, 3.55, (1.497, 81.5)),
        (139.79, 0.1, None),  # 5
        (29.719, 2.8, (1.6968, 55.5)),
        (64.004, d7, None),
        (45.698, 0.6, (2.001, 29.1)),
        (5.822, 3.65, None),
        (-48.405, 0.6, (1.76802, 49.2)),  # 10
        (35.061, 0.12, None),
        (43.892, 0.5, (1.91082, 35.3)),
        (11.45, 2.17, (1.95906, 17.5)),
        (-132.546, d14, None),
        (INF, 1.0, None),  # 15: stop
        (10.559, 4.17, (1.6935, 53.2)),
        (-40.951, 0.18, None),
        (18.894, 0.91, (1.60311, 60.6)),
        (25.147, 0.6, (2.001, 29.1)),
        (9.225, d20, None),  # 20
        (19.776, 3.57, (1.60311, 60.6)),
        (-10.881, 0.6, (2.00069, 25.5)),
        (-22.189, 0.15, None),
        (-118.535, 1.28, (1.51633, 64.1)),
        (-24.533, d25, None),  # 25
        (INF, 1.5, (1.515, 70)),
        (INF, 3.8, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9804369B2/embodiment-5")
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
