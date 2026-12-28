"""US8824059B2/table-9: zoom lens, 9 elements, 5.14 to 14.79 mm, f/2.8 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d7, d9, d17, d21
    1: (5.14, 2.8, 46.1, 4.828, 20.076, 9.198, 0.528068),
    2: (10.01, 3.7, 25.5, 3.577, 6.12, 15.067, 0.527196),
    3: (14.79, 4.6, 17.6, 3.373, 1.343, 20.615, 0.527147),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -7.135e-05, -2.976e-07, 4.932e-10),
    11: (0.0, -7.119e-05, -2.973e-06, 0.0),
    12: (0.0, 4.369e-04, -1.219e-05, 2.646e-07),
    16: (0.0, 6.438e-04, -1.986e-05, 0.0),
    17: (0.0, 7.189e-04, 3.582e-06, 0.0),
}  # fmt: skip


def rows(d7, d9, d17, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (26.132, 1.637, (1.804, 41.3)),  # 1
        (21.174, 0.2, (1.52972, 42.7)),
        (15.721, 1.2, None),
        (27.38, 1.349, (1.804, 44.2)),
        (9.537, 3.051, None),  # 5
        (120.978, 1.1, (1.6968, 55.5)),
        (10.544, d7, None),
        (16.317, 2.51, (1.84666, 23.8)),
        (49.115, d9, None),
        (INF, 1.0, None),  # 10: stop
        (7.355, 4.857, (1.49839, 81.4)),
        (-36.948, 0.177, None),
        (16.632, 2.019, (1.497, 81.6)),
        (-17.275, 2.02, (1.834, 37.3)),
        (9.369, 0.64, None),  # 15
        (13.748, 2.019, (1.552, 68.6)),
        (-18.593, d17, None),
        (INF, 0.5, (1.51633, 64.1)),
        (INF, 0.62, None),
        (INF, 0.5, (1.51633, 64.1)),  # 20
        (INF, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8824059B2/table-9")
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
