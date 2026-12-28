"""US12461348B2/example-6: zoom lens, 17 elements, 10.3 to 19.8 mm, f/2.89 to 4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d9, d10, d12, d14, d27, d29
    1: (10.3, 2.89, 61.76, 24.44, 2.17, 3.85, 2.01, 7.87, 1.19),
    2: (15.22, 3.5, 54.87, 9.22, 2.34, 4.2, 1.49, 7.76, 9.69),
    3: (19.8, 4.12, 47.54, 2.28, 2.1, 4.93, 1.0, 7.66, 17.64),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 3.92202e-08, -2.69648e-08, 6.09684e-11, -7.05373e-14, 4.15238e-17, -1.05285e-20),
    2: (-0.862038, 8.10669e-06, -3.15674e-08, -3.37489e-11, 3.31967e-13, -5.81678e-16, 3.32304e-19),
    22: (0.0, 2.2358e-05, -1.4342e-07, 1.13126e-09, -2.96786e-11, 1.87767e-13, 0.0),
    28: (0.0, 1.89068e-04, -1.82499e-06, 8.70129e-09, -5.29084e-11, 3.77732e-13, 0.0),
    29: (0.0, 1.81235e-04, -1.41031e-06, 3.38789e-09, 1.58728e-11, -5.28155e-14, 0.0),
}  # fmt: skip


def rows(d9, d10, d12, d14, d27, d29):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (36.245, 2.0, (1.7645, 49.1)),  # 1
        (18.26, 13.76, None),
        (36.879, 1.0, (1.95375, 32.3)),
        (18.0, 10.79, None),
        (53.599, 1.0, (1.497, 81.5)),  # 5
        (21.569, 8.03, None),
        (-31.559, 0.8, (1.43875, 94.7)),
        (31.309, 4.96, (1.883, 40.8)),
        (-94.449, d9, None),
        (INF, d10, None),  # 10: stop
        (53.95, 1.5, (1.66565, 35.6)),
        (-175.277, d12, None),
        (268.814, 0.8, (1.61772, 49.8)),
        (56.472, d14, None),
        (22.881, 0.5, (1.963, 24.1)),  # 15
        (10.376, 5.45, (1.90043, 37.4)),
        (94.514, 0.58, None),
        (-137.963, 0.5, (1.95375, 32.3)),
        (10.86, 3.42, (1.86966, 20)),
        (34.673, 0.1, None),  # 20
        (17.287, 5.79, (1.43875, 94.7)),
        (-61.411, 0.1, None),
        (16.219, 0.5, (2.0509, 26.9)),
        (11.08, 8.94, (1.43875, 94.7)),
        (-31.009, 0.5, None),  # 25
        (20.448, 1.0, (1.83481, 42.7)),
        (15.8, d27, None),
        (-15.305, 1.2, (1.854, 40.4)),
        (-22.734, d29, None),
        (-116.151, 6.84, (1.497, 81.5)),  # 30
        (-29.679, 11.35, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12461348B2/example-6")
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
