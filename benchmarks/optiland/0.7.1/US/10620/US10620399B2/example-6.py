"""US10620399B2/example-6: zoom lens, 24 elements, 20.81 to 120.52 mm, f/3.31. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 27

POSITIONS = {  # focal length, F-number, d14, d16, d23, d26
    1: (20.81, 3.31, 1.0, 1.0, 46.61, 15.08),
    2: (60.36, 3.31, 27.09, 15.0, 7.17, 14.43),
    3: (120.52, 3.31, 39.25, 18.97, 3.58, 1.89),
}


def rows(d14, d16, d23, d26):
    """Surfaces 1 to 44: radius, thickness, (index, Abbe number)."""
    return [
        (141.52029, 2.53, (1.772499, 49.6)),  # 1
        (52.25093, 21.72306, None),
        (-169.76115, 2.6, (1.695602, 59.05)),
        (227.38169, 0.385, None),
        (82.77517, 4.42635, (1.89286, 20.36)),  # 5
        (124.35002, 8.58347, None),
        (327.66786, 2.0, (1.755199, 27.51)),
        (118.32799, 14.02, (1.496999, 81.54)),
        (-110.23986, 9.77811, None),
        (106.66417, 2.22, (1.592701, 35.31)),  # 10
        (53.48612, 16.28831, (1.43875, 94.66)),
        (-149.79662, 0.12001, None),
        (82.59842, 6.25291, (1.695602, 59.05)),
        (756.00928, d14, None),
        (336.83164, 2.18103, (1.496999, 81.54)),  # 15
        (-474.99451, d16, None),
        (92.73731, 1.38, (1.882997, 40.76)),
        (31.26761, 6.12521, None),
        (-41.83728, 1.05, (1.695602, 59.05)),
        (50.59877, 4.82631, None),  # 20
        (62.85436, 4.13921, (1.698947, 30.13)),
        (-71.0323, 1.06003, (1.695602, 59.05)),
        (-133.54667, d23, None),
        (-39.50225, 1.0491, (1.63246, 63.77)),
        (33.98929, 4.617, (1.625882, 35.7)),  # 25
        (-303.50782, d26, None),
        (INF, 1.4, None),  # 27: stop
        (81.21019, 3.54813, (1.9165, 31.6)),
        (-126.01058, 0.1991, None),
        (30.62497, 8.16831, (1.496999, 81.54)),  # 30
        (-38.67212, 1.10094, (1.910823, 35.25)),
        (149.32004, 9.64313, None),
        (224495.80575, 3.55897, (1.749497, 35.28)),
        (-44.18529, 1.00088, None),
        (32.84667, 1.1, (1.900433, 37.37)),  # 35
        (16.11826, 5.42939, (1.63246, 63.77)),
        (44.78303, 0.12, None),
        (25.73387, 7.06096, (1.43875, 94.66)),
        (-28.99748, 2.0, (1.953748, 32.32)),
        (32.42687, 22.34713, None),  # 40
        (46.93465, 4.05539, (1.720467, 34.71)),
        (843.22322, 0.0, None),
        (INF, 2.3, (1.51633, 64.14)),
        (INF, 35.59573, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10620399B2/example-6")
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
    # From surface 42, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[41:-1])
    )
print(json.dumps(out))
