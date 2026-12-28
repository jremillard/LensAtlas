"""US8649105B2/example-3: zoom lens, 14 elements, 4.07 to 4.66 mm, f/3.6 to 3.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d11, d15, d16, d24, d26, d29
    1: (4.07, 3.6, 37.36, 0.4, 3.0, 8.55, 8.29, 0.58, 6.15, 6.51),
    2: (9.04, 4.5, 21.56, 1.98, 2.0, 4.56, 3.75, 9.11, 9.01, 3.65),
    3: (38.6, 5.74, 5.28, 16.93, 0.99, 1.45, 1.46, 14.51, 8.41, 4.26),
    4: (26.76, 5.0, 7.6, 14.39, 1.09, 1.54, 1.54, 14.33, 5.88, 6.79),
    5: (4.66, 3.8, 34.57, 0.4, 2.8, 7.99, 7.27, 2.16, 7.06, 5.61),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (-0.062115, -1.25254e-04, -3.37844e-06, -8.30551e-08),
    17: (-0.518633, -4.1816e-05, 3.45532e-07, 7.52442e-09),
    18: (-4.99082, 8.48305e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d15, d16, d24, d26, d29):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (45.965, 1.1, (1.84666, 23.9)),  # 1
        (20.646, 4.5, (1.59282, 68.6)),
        (148.532, 0.1, None),
        (23.64, 2.7, (1.883, 40.8)),
        (97.5, d5, None),  # 5
        (121.445, 1.0, (1.84954, 40.1)),
        (5.321, 3.4, None),
        (-10.529, 0.6, (1.883, 40.8)),
        (63.694, 0.1, None),
        (20.44, 1.6, (1.94595, 18)),  # 10
        (-25.819, d11, None),
        (INF, 8.0, (1.834, 37.2)),
        (INF, 0.7, None),
        (-17.119, 0.5, (1.48749, 70.2)),
        (-32.274, d15, None),  # 15
        (INF, d16, None),  # 16: stop
        (6.917, 2.8, (1.55332, 71.7)),
        (-39.185, 0.94, None),
        (16.248, 0.56, (1.834, 37.2)),
        (6.106, 1.08, None),  # 20
        (8.956, 3.1, (1.48749, 70.2)),
        (-8.123, 0.6, (1.83481, 42.7)),
        (-16.065, 0.4, None),
        (INF, d24, None),
        (43.211, 0.6, (1.48749, 70.2)),  # 25
        (9.52, d26, None),
        (10.837, 3.9, (1.48749, 70.2)),
        (-11.91, 0.5, (1.834, 37.2)),
        (-18.581, d29, None),
        (INF, 1.0, (1.51633, 64.1)),  # 30
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8649105B2/example-3")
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
    # From surface 29, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[28:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
