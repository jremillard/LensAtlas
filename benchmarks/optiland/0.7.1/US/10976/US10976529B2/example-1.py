"""US10976529B2/example-1: zoom lens, 28 elements, 4.668 to 58.584 mm, f/1.87 to 2.67. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 34

POSITIONS = {  # focal length, F-number, d21, d30, d33
    1: (4.668, 1.87, 0.7, 44.289, 9.547),
    2: (18.532, 1.87, 34.276, 5.906, 14.354),
    3: (58.584, 2.67, 46.96, 5.817, 1.759),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, 2.1935914e-06, -5.0559797e-10, 9.1907935e-14, -2.1402147e-17, 1.3105619e-20, -8.7349872e-25, -2.7360131e-27, 1.2785229e-30, -1.8338688e-34),
    3: (0.0, -4.8538826e-07, -7.7853267e-11, -1.8517438e-12, 2.7897779e-15, -5.6972175e-18, 1.1850253e-20, -1.3306389e-23, 7.2222926e-27, -1.5472028e-30),
    12: (0.0, 1.2228157e-06, -8.7891455e-11, -3.6792893e-13, 1.2054916e-15, -4.2351665e-18, 9.0596715e-21, -1.1002126e-23, 7.0252863e-27, -1.8328832e-30),
    35: (0.0, -2.844247e-06, -7.4852926e-11, 2.5660359e-11, -3.2690705e-13, 2.5112033e-15, -1.1779146e-17, 3.2475561e-20, -4.8092671e-23, 2.9424421e-26),
}  # fmt: skip


def rows(d21, d30, d33):
    """Surfaces 1 to 54: radius, thickness, (index, Abbe number)."""
    return [
        (652.30846, 3.0, (1.801, 34.97)),  # 1
        (33.7595, 17.0, None),
        (124.63661, 2.0, (1.497, 81.54)),
        (56.38859, 16.0, None),
        (-72.12334, 1.89, (1.95375, 32.32)),  # 5
        (-198.07683, 0.3, None),
        (136.27157, 6.589, (1.84666, 23.78)),
        (-278.19731, 0.75, None),
        (-2004.41018, 6.299, (1.53775, 74.7)),
        (-94.36831, 6.222, None),  # 10
        (113.96044, 7.688, (1.43875, 94.66)),
        (-181.6273, 4.123, None),
        (-77.01334, 1.8, (1.801, 34.97)),
        (-126.15373, 0.12, None),
        (185.80692, 1.8, (1.95375, 32.32)),  # 15
        (64.5532, 16.657, (1.43875, 94.66)),
        (-57.19284, 0.12, None),
        (253.63497, 7.656, (1.43387, 95.18)),
        (-91.79709, 0.12, None),
        (55.02016, 4.523, (1.72916, 54.68)),  # 20
        (96.38664, d21, None),
        (38.79891, 0.8, (2.0509, 26.94)),
        (15.69576, 4.865, None),
        (-32.50768, 0.8, (1.8707, 40.73)),
        (85.93254, 4.915, (1.80518, 25.42)),  # 25
        (-16.06678, 0.81, (1.7725, 49.6)),
        (72.79207, 0.12, None),
        (34.1044, 5.753, (1.69895, 30.13)),
        (-17.38443, 0.8, (1.95375, 32.32)),
        (-77.23556, d30, None),  # 30
        (-33.53919, 0.81, (1.72916, 54.68)),
        (58.585, 2.398, (1.84661, 23.88)),
        (-1601.08632, d33, None),
        (INF, 1.0, None),  # 34: stop
        (64.06267, 5.685, (1.80625, 40.91)),  # 35
        (-74.87345, 0.12, None),
        (130.80398, 5.406, (1.51742, 52.43)),
        (-44.36621, 1.0, (1.95375, 32.32)),
        (-230.37108, 34.525, None),
        (263.63019, 3.389, (1.84661, 23.88)),  # 40
        (-68.22276, 1.362, None),
        (41.47814, 6.117, (1.58913, 61.13)),
        (-52.11717, 1.0, (1.95375, 32.32)),
        (26.7792, 1.468, None),
        (30.77223, 9.606, (1.53775, 74.7)),  # 45
        (-26.15604, 1.0, (1.95375, 32.32)),
        (-92.07402, 0.12, None),
        (69.36894, 5.672, (1.48749, 70.24)),
        (-36.08818, 0.2, None),
        (INF, 1.0, (1.51633, 64.14)),  # 50
        (INF, 5.419, None),
        (INF, 33.0, (1.60859, 46.44)),
        (INF, 13.2, (1.51633, 64.05)),
        (INF, 5.481, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10976529B2/example-1")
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
    # From surface 49, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[48:-1])
    )
print(json.dumps(out))
