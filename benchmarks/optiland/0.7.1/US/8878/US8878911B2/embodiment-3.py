"""US8878911B2/embodiment-3: zoom lens, 23 elements, 4 to 16 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 31

POSITIONS = {  # focal length, F-number, half field, d19, d27, d30, d50
    1: (4.0, 2.0, 36.87, 0.7, 18.98, 2.6, 4.975162),
    2: (8.0, 2.0, 20.56, 11.92, 7.14, 3.22, 4.980048),
    3: (12.0, 2.0, 14.04, 16.79, 3.0, 2.49, 4.973245),
    4: (14.0, 2.0, 12.09, 18.37, 2.05, 1.87, 4.96942),
    5: (16.0, 2.0, 10.62, 19.61, 1.52, 1.15, 4.980209),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (12487.9, 9.02225e-06, -1.16605e-08, 1.77122e-11, -2.7831e-14, 2.62952e-17),
    10: (137.597, 3.22128e-06, -1.54134e-10, -6.77015e-12, 1.95768e-14, -1.8627e-17),
}  # fmt: skip


def rows(d19, d27, d30, d50):
    """Surfaces 1 to 50: radius, thickness, (index, Abbe number)."""
    return [
        (-3184.612, 1.5, (1.883, 40.8)),  # 1
        (23.636, 9.77, None),
        (-43.222, 1.2, (1.816, 46.6)),
        (5869.106, 1.28, None),
        (52.203, 3.89, (1.84666, 23.8)),  # 5
        (1289.119, 1.5, None),
        (INF, 5.0, (1.51633, 64.1)),
        (INF, 35.0, None),
        (33.605, 4.3, (1.60311, 60.6)),
        (326.994, 3.0, None),  # 10
        (INF, 30.0, (1.51633, 64.1)),
        (INF, 3.0, None),
        (-644.302, 1.0, (1.72047, 34.7)),
        (22.413, 4.9, (1.497, 81.5)),
        (-142.104, 0.15, None),  # 15
        (101.949, 2.39, (1.5924, 68.3)),
        (-120.071, 0.15, None),
        (23.761, 3.06, (1.60311, 60.6)),
        (68.646, d19, None),
        (69.579, 0.7, (1.883, 40.8)),  # 20
        (11.334, 1.93, None),
        (-20.021, 0.7, (1.816, 46.6)),
        (73.491, 0.81, None),
        (28.424, 2.49, (1.78472, 25.7)),
        (-29.724, 0.56, None),  # 25
        (-16.625, 0.7, (1.64, 60.1)),
        (-26.261, d27, None),
        (-18.427, 0.7, (1.72916, 54.7)),
        (26.816, 1.63, (1.80518, 25.4)),
        (1131.942, d30, None),  # 30
        (INF, 1.7, None),  # 31: stop
        (126.595, 3.11, (1.58913, 61.1)),
        (-26.015, 0.15, None),
        (40.799, 0.7, (1.83481, 42.7)),
        (20.547, 3.87, (1.50137, 56.4)),  # 35
        (-69.513, 8.22, None),
        (81.309, 4.18, (1.48749, 70.2)),
        (-17.98, 0.7, (1.83481, 42.7)),
        (-132.696, 0.24, None),
        (16.926, 3.18, (1.58913, 61.1)),  # 40
        (42.506, 10.0, None),
        (56.339, 0.7, (1.883, 40.8)),
        (12.573, 0.37, None),
        (13.469, 4.36, (1.497, 81.5)),
        (-34.851, 0.15, None),  # 45
        (25.511, 2.43, (1.50137, 56.4)),
        (-175.683, 5.0, None),
        (INF, 21.0, (1.70154, 41.2)),
        (INF, 6.75, (1.51633, 64.1)),
        (INF, d50, None),  # 50
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8878911B2/embodiment-3")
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
