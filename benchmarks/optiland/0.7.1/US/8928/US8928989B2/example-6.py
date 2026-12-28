"""US8928989B2/example-6: zoom lens, 13 elements, 5.15 to 72.05 mm, f/3.31 to 6.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d5, d11, d15, d23, d25, d27, d31
    1: (5.15, 3.31, 33.51, 0.68, 7.04, 13.16, 1.26, 7.34, 7.92, 0.49493),
    2: (16.68, 4.55, 13.08, 7.7, 2.34, 4.6, 9.82, 7.2, 8.06, 0.477074),
    3: (72.05, 6.07, 3.08, 16.59, 0.83, 0.3, 14.12, 12.37, 2.89, 0.442388),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.384786, 6.27857e-05, 4.96701e-07, 9.99933e-08, -9.53117e-10),
    16: (-0.690777, -2.90468e-05, -2.03489e-07, -3.95408e-09, 0.0),
    17: (-33.242, -5.36955e-05, 0.0, 0.0, 0.0),
    26: (0.0, -2.18835e-05, -5.64572e-08, -1.39247e-09, 0.0),
}  # fmt: skip


def rows(d5, d11, d15, d23, d25, d27, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (33.995, 1.1, (1.84666, 23.8)),  # 1
        (19.237, 4.0, (1.59282, 68.6)),
        (129.013, 0.1, None),
        (21.484, 2.0, (1.7725, 49.6)),
        (77.246, d5, None),  # 5
        (2770.857, 1.05, (1.85135, 40.1)),
        (6.075, 3.88, None),
        (-14.789, 0.6, (1.883, 40.8)),
        (35.129, 0.1, None),
        (19.661, 2.5, (1.94595, 18)),  # 10
        (-27.291, d11, None),
        (INF, 8.0, (1.834, 37.2)),
        (INF, 0.81, None),
        (-16.935, 0.6, (1.883, 40.8)),
        (-34.443, d15, None),  # 15
        (8.939, 2.6, (1.55332, 71.7)),
        (-37.742, 1.0, None),
        (INF, 1.0, None),  # 18: stop
        (11.439, 0.6, (1.8061, 33.3)),
        (7.214, 1.18, None),  # 20
        (13.305, 2.8, (1.497, 81.5)),
        (-7.865, 0.6, (1.883, 40.8)),
        (-15.269, d23, None),
        (-37.463, 0.7, (1.48749, 70.2)),
        (13.868, d25, None),  # 25
        (13.687, 3.15, (1.48749, 70.2)),
        (-25.41, d27, None),
        (INF, 0.3, (1.51633, 64.1)),
        (INF, 1.5, None),
        (INF, 0.5, (1.51633, 64.1)),  # 30
        (INF, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8928989B2/example-6")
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
