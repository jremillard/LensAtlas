"""US8164674B2/example-6: zoom lens, 9 elements, 5.042 to 48.604 mm, f/2.83 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d3, d8, d14, d16, d20
    1: (5.04213, 2.82526, 40.35, 0.3, 13.48096, 2.06125, 3.36402, 0.38647),
    2: (15.62558, 4.97425, None, 7.27085, 6.43344, 12.78177, 1.02045, 0.41639),
    3: (48.60408, 6.0, None, 18.21919, 0.21034, 17.21727, 1.92846, 0.43319),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 8.3809e-06, 1.1954e-08, 7.4863e-11, -2.0898e-12, 0.0),
    4: (0.0, -2.8582e-04, 1.596e-05, -5.1652e-07, 7.2923e-09, -4.1716e-11),
    5: (0.0, -2.6296e-05, 3.2055e-06, 1.0291e-06, -1.2688e-08, -1.2986e-09),
    8: (0.0, -4.0466e-04, 3.951e-06, -8.1664e-07, 2.8866e-08, -5.7841e-11),
    10: (0.0, -2.7296e-04, 1.5915e-05, -7.9974e-08, 4.8361e-07, 2.081e-08),
    11: (0.0, 1.21e-03, 4.9644e-05, -2.6834e-06, 1.7408e-06, -5.0032e-10),
    15: (-1.2413, 2.4587e-04, 6.1111e-06, -1.0328e-06, 0.0, 0.0),
    16: (-20.6197, -2.7845e-04, -2.6018e-07, -7.4384e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d8, d14, d16, d20):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (40.5092, 3.8407, (1.788, 47.37)),  # 1
        (-31.378, 0.0996, (1.63387, 23.38)),
        (-178.3296, d3, None),
        (325.4751, 0.8, (1.85135, 40.1)),
        (6.5718, 2.9145, None),  # 5
        (-94.5898, 1.4574, (1.94595, 17.98)),
        (-15.2329, 0.7, (1.7432, 49.34)),
        (118.2346, d8, None),
        (INF, 0.0, None),  # 9: stop
        (4.7528, 2.3618, (1.59201, 67.02)),  # 10
        (-21.9098, 0.101, None),
        (6.4631, 1.6574, (1.497, 81.54)),
        (-6.7779, 0.5689, (1.62004, 36.26)),
        (3.2368, d14, None),
        (20.7709, 3.1434, (1.52542, 55.78)),  # 15
        (-13.8253, d16, None),
        (INF, 0.4, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8164674B2/example-6")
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
    # From surface 16, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[15:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
