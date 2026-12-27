"""US7907349B2/example-5: zoom lens, 11 elements, 5.1 to 48.86 mm, f/3.26 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d3, d8, d15, d17
    1: (5.1, 3.26, 40.89, 0.3, 16.84, 5.59, 2.7),
    2: (15.8, 5.08, None, 8.95, 8.23, 15.6, 2.41),
    3: (48.86, 6.0, None, 18.78, 1.89, 20.83, 3.15),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 1.02574e-05, -8.39719e-09, -2.64754e-11, 6.83943e-14, 0.0),
    4: (0.0, -4.53875e-04, 8.57002e-06, -5.72889e-08, -1.82066e-10, 5.38084e-12),
    5: (0.0, -5.72218e-04, -1.74178e-05, 1.29422e-06, -7.64954e-08, 1.117e-09),
    8: (0.0, -2.79269e-04, -5.09169e-07, -3.54014e-07, 2.17717e-08, -5.52704e-10),
    10: (0.0, 7.16997e-05, -5.79853e-06, 8.68128e-06, -8.87271e-07, 5.14981e-08),
    12: (0.0, 1.16525e-03, 1.42264e-05, 1.18891e-05, -9.27354e-07, 7.40194e-08),
    18: (0.0, -6.75878e-04, 3.47904e-05, -3.62323e-06, 6.43945e-08, 0.0),
    19: (0.0, 1.33179e-03, -1.05913e-04, 8.70045e-08, 3.74188e-08, 0.0),
}  # fmt: skip


def rows(d3, d8, d15, d17):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (22.7, 1.0, (1.92286, 20.88)),  # 1
        (18.012, 3.9, (1.59201, 67.02)),
        (-102.764, d3, None),
        (-8030.03, 0.8, (1.85135, 40.1)),
        (5.388, 3.1, None),  # 5
        (-40.199, 1.72, (1.94595, 17.98)),
        (-11.633, 0.7, (1.864, 40.58)),
        (-34.847, d8, None),
        (INF, 0.0, None),  # 9: stop
        (5.354, 1.6, (1.58313, 59.46)),  # 10
        (5.033, 1.3, (1.58421, 60.8)),
        (-41.162, 0.1, None),
        (7.397, 1.8, (1.497, 81.54)),
        (-6.139, 0.44, (1.60342, 38.03)),
        (4.076, d15, None),  # 15
        (20.782, 2.62, (1.497, 81.54)),
        (-16.559, d17, None),
        (46.247, 1.2, (1.5254, 55.78)),
        (-43.569, 0.3, None),
        (INF, 0.4, (1.51633, 64.14)),  # 20
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7907349B2/example-5")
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 19, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[18:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
