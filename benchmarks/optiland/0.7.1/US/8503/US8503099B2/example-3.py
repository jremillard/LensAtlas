"""US8503099B2/example-3: zoom lens, 11 elements, 6.49 to 18.35 mm, f/3.46 to 4.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, d6, d11, d17, d22, d26
    1: (6.49, 3.46, 1.3281, 6.9247, 4.7633, 5.7268, 0.599747),
    2: (12.42, 4.04, 5.1577, 3.095, 2.4074, 8.0827, 0.599678),
    3: (18.35, 4.41, 7.2028, 1.05, 1.2377, 9.2525, 0.599495),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-2.5628, 5.9482e-05, -5.0922e-07, 3.3737e-09, -3.2731e-11),
    8: (-10.0, 1.6926e-03, -5.791e-05, 6.6386e-07, 9.8033e-08),
    13: (-0.5521, 1.1451e-04, 2.1327e-05, -1.1862e-06, 1.2675e-07),
    19: (-10.0, -5.6183e-04, 3.8657e-05, -1.1222e-06, 2.5253e-09),
}  # fmt: skip


def rows(d6, d11, d17, d22, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (33.7718, 0.8, (1.94595, 17.98)),  # 1
        (11.7461, 2.5, None),
        (INF, 9.0, (1.83481, 42.71)),
        (INF, 0.2, None),
        (13.9344, 2.6, (1.77377, 47.18)),  # 5
        (-27.5986, d6, None),
        (-61.3807, 0.9, (1.8208, 42.71)),
        (8.9234, 1.4, None),
        (-12.0258, 0.8, (1.816, 46.62)),
        (11.6524, 1.35, (1.94595, 17.98)),  # 10
        (-97.7336, d11, None),
        (INF, 0.5, None),  # 12: stop
        (7.7058, 1.5, (1.68863, 52.85)),
        (-25.972, 0.15, None),
        (13.8124, 1.9, (1.6516, 58.55)),  # 15
        (-4.5044, 0.8, (1.83481, 42.71)),
        (9.1795, d17, None),
        (10.2475, 2.15, (1.58913, 61.16)),
        (-10.8582, 0.1, None),
        (6.9779, 2.15, (1.48749, 70.23)),  # 20
        (-13.5284, 0.8, (1.79504, 28.54)),
        (5.9758, d22, None),
        (INF, 0.65, (1.54437, 70.51)),
        (INF, 0.4, None),
        (INF, 0.5, (1.51633, 64.14)),  # 25
        (INF, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8503099B2/example-3")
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
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
