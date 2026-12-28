"""US9250426B2/example-2: zoom lens, 17 elements, 4.28 to 168.87 mm, f/1.65 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d7, d15, d23, d28
    1: (4.28, 1.65, 35.05, 0.69, 29.25, 8.06, 3.78),
    2: (63.65, 5.13, 2.7, 26.25, 3.68, 2.56, 9.28),
    3: (168.87, 5.6, 1.02, 29.74, 0.2, 11.23, 0.61),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, -4.05207e-05, -2.89504e-07, 1.24205e-09, -1.81816e-11),
    19: (0.0, 9.6947e-06, -1.98038e-07, 0.0, 0.0),
    24: (0.0, -1.08769e-04, 4.01759e-07, -2.93577e-08, 6.4799e-10),
}  # fmt: skip


def rows(d7, d15, d23, d28):
    """Surfaces 1 to 34: radius, thickness, (index, Abbe number)."""
    return [
        (64.743, 1.3, (1.85478, 24.8)),  # 1
        (39.039, 5.31, (1.497, 81.5)),
        (1082.905, 0.1, None),
        (41.036, 3.37, (1.497, 81.5)),
        (155.293, 0.1, None),  # 5
        (28.575, 3.23, (1.57595, 73.2)),
        (70.577, d7, None),
        (107.817, 0.45, (2.001, 29.1)),
        (6.284, 2.86, None),
        (-17.096, 1.38, (1.9626, 17.2)),  # 10
        (-9.005, 0.4, (1.99702, 30.2)),
        (38.879, 0.1, None),
        (17.364, 2.08, (1.95906, 17.5)),
        (-21.471, 0.4, (1.99947, 29.7)),
        (64286.794, d15, None),  # 15
        (INF, 0.8, None),
        (INF, 1.5, None),  # 17: stop
        (15.571, 2.97, (1.6935, 53.2)),
        (-1612.945, 0.1, None),
        (25.01, 1.94, (1.53826, 75.9)),  # 20
        (357.658, 0.1, None),
        (30.103, 0.6, (1.98074, 21.8)),
        (18.142, d23, None),
        (28.511, 1.31, (1.55332, 71.7)),
        (-105.864, 0.1, None),  # 25
        (17.838, 0.5, (1.95906, 17.5)),
        (12.863, 2.69, (1.497, 81.5)),
        (-25.752, d28, None),
        (-20.696, 0.5, (1.97085, 33.1)),
        (9.557, 2.24, None),  # 30
        (16.48, 1.74, (1.71139, 29.5)),
        (-14.202, 0.5, None),
        (INF, 2.2, (1.516, 64.2)),
        (INF, 3.89, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9250426B2/example-2")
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
    # From surface 32, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[31:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
