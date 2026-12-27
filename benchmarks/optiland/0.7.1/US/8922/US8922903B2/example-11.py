"""US8922903B2/example-11: zoom lens, 14 elements, 1 to 1.7 mm, f/2.2 to 2.82. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d11, d14, d16, d22, d26
    1: (1.0, 2.2, 0.5857, 0.0847, 0.424, 0.0653, 0.1267, 0.000142),
    2: (1.304, 2.44, 0.3149, 0.2231, 0.443, 0.1327, 0.1727, 0.000168),
    3: (1.7, 2.82, 0.0801, 0.3392, 0.2924, 0.2768, 0.298, 0.000112),
}


def rows(d6, d11, d14, d16, d22, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (1.0496, 0.1357, (1.8061, 33.27)),  # 1: stop
        (41.1193, 0.1747, None),
        (7.2721, 0.0429, (1.65844, 50.88)),
        (0.7193, 0.0857, None),
        (-1.3534, 0.0257, (1.72342, 37.95)),  # 5
        (1.9501, d6, None),
        (-9.1459, 0.0334, (1.60342, 38.03)),
        (0.6413, 0.1868, (1.618, 63.33)),
        (-1.1448, 0.0028, None),
        (1.3607, 0.0658, (1.6968, 55.53)),  # 10
        (-28.5952, d11, None),
        (-1.02, 0.0258, (1.72342, 37.95)),
        (-2.9413, 0.0557, (1.497, 81.54)),
        (-1.4262, d14, None),
        (0.8889, 0.1143, (1.497, 81.54)),  # 15
        (-9.3303, d16, None),
        (1.1465, 0.0858, (1.8, 29.84)),
        (-0.6821, 0.0571, (1.53172, 48.84)),
        (0.3993, 0.1308, None),
        (-0.3629, 0.0192, (1.7552, 27.51)),  # 20
        (0.6311, 0.1571, (1.62041, 60.29)),
        (-0.473, d22, None),
        (0.9027, 0.1, (1.74, 28.3)),
        (-3.6047, 0.2861, None),
        (INF, 0.4289, (1.5168, 64.2)),  # 25
        (INF, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8922903B2/example-11")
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
    # From surface 24, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[23:-1])
    )
print(json.dumps(out))
