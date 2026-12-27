"""US10620399B2/example-5: zoom lens, 24 elements, 20.84 to 120.65 mm, f/3.31. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 28

POSITIONS = {  # focal length, F-number, d15, d17, d24, d27
    1: (20.84, 3.31, 0.15, 1.0, 37.14, 25.73),
    2: (60.43, 3.31, 24.27, 14.99, 3.28, 21.48),
    3: (120.65, 3.31, 35.03, 18.97, 8.3, 1.71),
}


def rows(d15, d17, d24, d27):
    """Surfaces 1 to 45: radius, thickness, (index, Abbe number)."""
    return [
        (351.51134, 2.53, (1.772499, 49.6)),  # 1
        (58.96679, 25.71058, None),
        (-165.96934, 2.60041, (1.695602, 59.05)),
        (438.51863, 0.38517, None),
        (96.24927, 3.97797, (1.89286, 20.36)),  # 5
        (152.74199, 7.45066, None),
        (INF, 7.63521, (1.43875, 94.66)),
        (-131.92076, 0.12, None),
        (409.13255, 5.76407, (1.43875, 94.66)),
        (-220.57814, 7.9929, None),  # 10
        (108.72751, 2.2, (1.755199, 27.51)),
        (55.83386, 14.41684, (1.43875, 94.66)),
        (-168.55158, 0.12, None),
        (73.70666, 6.42934, (1.63246, 63.77)),
        (597.12639, d15, None),  # 15
        (137.71857, 2.63139, (1.496999, 81.54)),
        (-1305.73558, d17, None),
        (87.40326, 1.38, (1.834807, 42.72)),
        (30.33959, 6.29623, None),
        (-51.31471, 1.05, (1.695602, 59.05)),  # 20
        (48.76135, 8.19661, None),
        (68.58699, 3.87635, (1.698947, 30.13)),
        (-74.53716, 1.06, (1.695602, 59.05)),
        (-291.58007, d24, None),
        (-41.67152, 1.05055, (1.63246, 63.77)),  # 25
        (53.61308, 3.93485, (1.625882, 35.7)),
        (-158.08561, d27, None),
        (INF, 1.72135, None),  # 28: stop
        (112.40514, 3.36815, (1.9165, 31.6)),
        (-107.74797, 0.20079, None),  # 30
        (32.65637, 7.66863, (1.496999, 81.54)),
        (-44.1394, 1.1, (1.910823, 35.25)),
        (146.0404, 11.71151, None),
        (88.13789, 3.58259, (1.749497, 35.28)),
        (-61.95479, 0.99901, None),  # 35
        (81.54848, 1.1, (1.900433, 37.37)),
        (20.55629, 4.9189, (1.63246, 63.77)),
        (122.56273, 0.12011, None),
        (27.72661, 9.31235, (1.43875, 94.66)),
        (-30.83758, 1.99952, (1.953748, 32.32)),  # 40
        (28.75987, 20.68485, None),
        (49.85885, 4.26967, (1.720467, 34.71)),
        (-342.76867, 0.0, None),
        (INF, 2.3, (1.51633, 64.14)),
        (INF, 33.79607, None),  # 45
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10620399B2/example-5")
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
    # From surface 43, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[42:-1])
    )
print(json.dumps(out))
