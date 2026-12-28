"""US9939620B2/data-5: zoom lens, 14 elements, 4.64 to 179.99 mm, f/1.65 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d21, d24
    1: (4.64, 1.65, 32.89, 0.6, 42.92, 7.64, 11.44),
    2: (9.33, 1.92, 17.83, 15.89, 27.63, 5.33, 13.75),
    3: (39.14, 2.74, 4.38, 33.59, 9.93, 2.76, 16.32),
    4: (179.99, 4.6, 0.95, 40.83, 2.69, 17.08, 2.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (2.01519, -1.01119e-05, 3.42713e-06, 5.34517e-08, 1.16196e-13),
    19: (-0.576782, -6.61263e-05, 2.94737e-06, -1.43738e-08, 9.78697e-13),
    22: (-0.907988, -3.22561e-05, -9.81704e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d14, d21, d24):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (174.209, 1.5, (1.95375, 32.3)),  # 1
        (59.606, 7.19, (1.497, 81.5)),
        (-232.79, 0.15, None),
        (57.418, 5.11, (1.497, 81.5)),
        (2552.334, 0.1, None),  # 5
        (37.157, 3.84, (1.59522, 67.7)),
        (89.811, d7, None),
        (54.494, 0.55, (2.001, 29.1)),
        (8.54, 3.81, None),
        (-50.421, 0.5, (1.91082, 35.3)),  # 10
        (24.217, 0.79, None),
        (17.102, 3.28, (1.95906, 17.5)),
        (-57.577, 0.5, (1.91082, 35.3)),
        (77.3, d14, None),
        (INF, 1.0, None),  # 15: stop
        (16.249, 3.06, (1.713, 53.9)),
        (331.428, 9.41, None),
        (-13.164, 1.0, (1.88202, 37.2)),
        (19.324, 0.87, None),
        (23.243, 4.55, (1.497, 81.5)),  # 20
        (-11.353, d21, None),
        (15.785, 5.41, (1.4971, 81.6)),
        (-17.873, 0.6, (1.92286, 18.9)),
        (-20.541, d24, None),
        (37.927, 0.5, (1.7725, 49.6)),  # 25
        (33.332, 1.0, None),
        (INF, 1.44, (1.51633, 64.1)),
        (INF, 3.81, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9939620B2/data-5")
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
    # From surface 26, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[25:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
