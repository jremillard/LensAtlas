"""US7589907B2/example-1: zoom lens, 7 elements, 4.1 to 11.27 mm, f/3.8 to 6.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, d2, d6, d13
    1: (4.1, 3.8, 2.995, 2.872, 0.3),
    2: (7.17, 5.13, 3.027, 0.697, 2.444),
    3: (11.27, 6.63, 0.989, 0.3, 4.878),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12, A14
    2: (-0.2296, -0.0014180629, -8.8398882e-05, 1.952847e-06, 0.0, 0.0, 0.0),
    3: (0.0, -0.033068375, 0.0039398821, -0.00018737833, 2.7058285e-06, 0.0, 0.0),
    4: (0.0, -0.039039586, 0.0073753286, -0.00099058924, 8.1201667e-05, 0.0, 0.0),
    8: (0.0, -0.0020382164, 0.00085187093, -0.0016190564, -0.00069350102, 5.4582807e-05, -1.7061284e-08),
    9: (0.0, 0.019353064, -0.005716203, -0.008871523, 0.00050202622, -1.3585211e-12, -6.8501054e-14),
    10: (0.0, -0.01576491, -0.055730213, 0.0084228132, -0.033655032, 0.0, 0.0),
    11: (0.0, 0.026179294, -0.023416204, -0.012747407, 0.0097002005, 0.0, 0.0),
    12: (0.0, -0.0023684219, 0.0019953935, -0.00026514878, 7.9490032e-06, 0.0, 0.0),
    13: (0.0, -0.0096175045, 0.00067168016, -3.36245e-05, 5.2791264e-06, -8.1242087e-07, 0.0),
    14: (0.0, 0.021590674, -0.0055448216, 0.00023574508, 1.9682741e-06, 9.9803106e-10, -3.097402e-11),
    15: (0.0, 0.036689323, -0.0070023197, 0.00046883628, -1.9551431e-05, 1.0730365e-06, -3.4566514e-08),
}  # fmt: skip


def rows(d2, d6, d13):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (12.078, 0.6, (1.835, 42.98)),  # 1
        (5.119, d2, None),
        (6.303, 0.7, (1.68863, 52.9)),
        (2.576, 0.066, None),
        (2.885, 1.152, (1.90366, 31.32)),  # 5
        (3.704, d6, None),
        (INF, 0.0, None),  # 7: stop
        (1.727, 1.094, (1.66547, 55.2)),
        (-28.863, 0.576, None),
        (-193.808, 0.6, (2.0017, 20.6)),  # 10
        (3.356, 1.727, None),
        (-41.208, 1.321, (1.80486, 24.74)),
        (-10.951, d13, None),
        (-25.763, 0.7, (1.6355, 23.89)),
        (-11.132, 0.2, None),  # 15
        (INF, 0.5, (1.5168, 64.2)),
        (INF, 0.498, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7589907B2/example-1")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
