"""US8018659B2/example-22: zoom lens, 13 elements, 6.052 to 29.958 mm, f/3.44 to 5.9. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d9, d14, d15, d20, d22
    1: (6.05246, 3.4418, 36.1, 0.59837, 8.90529, 6.97823, 3.60819, 5.5732),
    2: (13.53342, 4.0614, 15.9, 5.38111, 4.13335, 4.84538, 5.34088, 5.95709),
    3: (29.95794, 5.9, 7.2, 8.10776, 1.39591, 1.19776, 13.46137, 1.50052),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-0.3349, 1.1045e-04, -3.9973e-06, 6.1093e-08),
    6: (-0.018, -8.0112e-05, 1.0261e-05, -2.8958e-07),
    7: (-0.0596, 4.4889e-05, -8.9801e-07, -1.4756e-08),
    12: (-0.3292, 9.0701e-04, -1.0864e-04, 4.3549e-06),
    13: (-1.0, 2e-04, 0.0, 0.0),
    14: (2.5284, 6.5779e-04, -7.5772e-05, 3.5817e-06),
    16: (-0.5897, 1.8059e-04, 1.635e-05, 1.5709e-06),
    17: (-0.7459, 6.0932e-04, 1.3233e-05, 3.0884e-06),
    21: (-0.697, -1.8793e-04, 2.4704e-05, -8.8962e-07),
}  # fmt: skip


def rows(d9, d14, d15, d20, d22):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (29.7801, 1.0, (2.14352, 17.77)),  # 1
        (10.4674, 2.0, None),
        (INF, 9.8, (2.14352, 17.77)),
        (INF, 0.2, None),
        (57.5878, 0.1, (1.63494, 23.22)),  # 5
        (24.4109, 2.4, (1.8061, 40.92)),
        (-25.9249, 0.15, None),
        (19.6941, 1.8, (1.8061, 40.92)),
        (-104.0816, d9, None),
        (-46.5255, 0.5, (1.816, 46.62)),  # 10
        (11.8487, 0.9, None),
        (-15.9173, 0.6, (1.6935, 53.21)),
        (10.1569, 0.5, (1.73, 16.5)),
        (102.1849, d14, None),
        (INF, d15, None),  # 15: stop
        (7.5583, 2.5, (1.83481, 42.71)),
        (-23.9703, 0.15, None),
        (15.0114, 1.6, (1.6968, 55.53)),
        (-21.1796, 0.5, (2.00069, 25.46)),
        (6.7941, d20, None),  # 20
        (11.3456, 1.6, (1.5254, 56.25)),
        (-132.5592, d22, None),
        (-8.3919, 0.6, (2.14352, 17.77)),
        (-29.541, 2.0, (1.51633, 64.14)),
        (-6.6963, 0.6, None),  # 25
        (INF, 0.8, (1.51633, 64.14)),
        (INF, 0.8005, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8018659B2/example-22")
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
