"""US9958654B2/data-9: zoom lens, 10 elements, 3.09 to 31.19 mm, f/1.85 to 2.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d16, d19
    1: (3.09, 1.85, 27.02, 0.46, 10.33, 3.11, 2.82),
    2: (10.29, 2.02, 8.7, 6.65, 4.14, 1.79, 4.14),
    3: (31.19, 2.47, 2.89, 10.13, 0.67, 5.34, 0.58),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -1.44701e-03, 5.78416e-05, -5.51546e-06, 8.28081e-07),
    14: (0.0, 2.73274e-03, 1.12301e-04, 0.0, 0.0),
    17: (0.0, 5.07189e-04, -4.63233e-04, 1.41768e-04, -1.65697e-05),
}  # fmt: skip


def rows(d5, d11, d16, d19):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (21.241, 0.6, (1.92286, 18.9)),  # 1
        (11.862, 2.5, (1.59522, 67.7)),
        (86.443, 0.15, None),
        (12.421, 1.86, (1.91082, 35.3)),
        (36.855, d5, None),  # 5
        (33.489, 0.35, (1.83481, 42.7)),
        (3.493, 1.91, None),
        (-11.59, 0.3, (1.59522, 67.7)),
        (7.91, 0.1, None),
        (6.328, 1.02, (1.92286, 18.9)),  # 10
        (18.159, d11, None),
        (INF, 0.0, None),  # 12: stop
        (4.03, 2.39, (1.76802, 49.2)),
        (-9.473, 0.15, None),
        (81.986, 0.35, (1.85478, 24.8)),  # 15
        (3.839, d16, None),
        (8.435, 1.47, (1.76802, 49.2)),
        (-8.231, 0.3, (1.95906, 17.5)),
        (-16.551, d19, None),
        (INF, 0.8, (1.51, 60)),  # 20
        (INF, 1.1, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9958654B2/data-9")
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
    # From surface 19, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[18:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
