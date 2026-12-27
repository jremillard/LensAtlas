"""US8896929B2/table-5: zoom lens, 16 elements, 1 to 1.6 mm, f/2 to 2.54. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d9, d14, d17, d19, d26, d30
    1: (1.0, 2.0, 0.6351, 0.0203, 0.1672, 0.1637, 0.0041, 0.000038),
    2: (1.265, 2.2, 0.3014, 0.078, 0.1463, 0.1734, 0.2913, -0.000023),
    3: (1.6, 2.54, 0.002, 0.1106, 0.0295, 0.2245, 0.6239, -0.000003),
}


def rows(d9, d14, d17, d19, d26, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (1.0995, 0.1063, (1.71299, 53.87)),  # 1: stop
        (13.7838, 0.0281, None),
        (1.5892, 0.0339, (1.497, 81.54)),
        (1.0084, 0.0694, None),
        (-16.8695, 0.0305, (1.8061, 40.92)),  # 5
        (0.9069, 0.1093, None),
        (-1.176, 0.0272, (1.8061, 40.92)),
        (1.9894, 0.0745, (1.84666, 23.78)),
        (-2.2174, d9, None),
        (2.3452, 0.034, (1.497, 81.54)),  # 10
        (1.4579, 0.0905, (1.58913, 61.14)),
        (-3.622, 0.0027, None),
        (0.9928, 0.0714, (1.71299, 53.87)),
        (3.0752, d14, None),
        (0.9219, 0.1244, (1.58913, 61.14)),  # 15
        (-5.0856, 0.0271, (1.80518, 25.42)),
        (1.2344, d17, None),
        (0.5563, 0.0733, (1.63854, 55.38)),
        (1.4131, d19, None),
        (0.6055, 0.0203, (1.62004, 36.26)),  # 20
        (0.2627, 0.3847, None),
        (-0.306, 0.0238, (1.51742, 52.43)),
        (0.5606, 0.16, (1.497, 81.54)),
        (-0.6692, 0.0027, None),
        (-3.304, 0.1297, (1.63854, 55.38)),  # 25
        (-0.5018, d26, None),
        (1.3974, 0.0594, (1.63854, 55.38)),
        (-5.5125, 0.2658, None),
        (INF, 0.4055, (1.51633, 64.14)),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8896929B2/table-5")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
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
    # From surface 28, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[27:-1])
    )
print(json.dumps(out))
