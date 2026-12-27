"""US9772477B2/example-3: zoom lens, 12 elements, 1 to 1.2 mm, f/1.51 to 1.72. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d11, d13, d20, d24
    1: (1.0, 1.51, 0.35, 0.8339, 0.0519, 0.0223, -0.010934),
    2: (1.13, 1.62, 0.1665, 0.6819, 0.2348, 0.1749, -0.01403),
    3: (1.2, 1.72, 0.086, 0.5874, 0.3309, 0.2539, -0.015887),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    5: (-337.11973, 1.2963606e-15, 1.322438e-01, -2.4177805e-01, -1.2486484e+00, 9.2616621e+00, -2.072336e+01, 1.086542e+01, 3.9272926e+00, 6.4657407e+01, -1.5000771e+02, 1.7259167e+01, 2.1683576e+02, -2.0930027e+02, 5.7474366e+01),
    6: (42489.5, 6.0986115e-16, 1.2202871e-01, -1.0192507e+00, 2.8819778e+00, 8.531965e-01, -2.9431851e+01, 8.75105e+01, -1.4072691e+02, 1.5732756e+02, -1.1506275e+02, -2.82709e+01, 1.8576997e+02, -1.7485405e+02, 5.4470982e+01),
    14: (0.0, 0.0, -1.6735006e+00, 0.0, 4.6336068e+00, 0.0, -1.4149977e+01, 0.0, 2.0283165e+01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, 0.0, -1.817849e+00, 0.0, 4.9873844e+00, 0.0, -1.800598e+01, 0.0, 2.4756492e+01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d11, d13, d20, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (2.1975, 0.0783, (1.62299, 58.16)),  # 1: stop
        (0.9348, 0.4395, None),
        (-7.7612, 0.066, (1.497, 81.61)),
        (1.8937, 0.2395, None),
        (-17.9849, 0.156, (1.491, 57.58)),  # 5
        (-171.5944, d6, None),
        (4.1037, 0.2109, (1.8061, 33.27)),
        (-7.4694, 0.0098, None),
        (2.4263, 0.4501, (1.834, 37.16)),
        (-1.6022, 0.0685, (1.80518, 25.42)),  # 10
        (121.0502, d11, None),
        (1.7765, 0.1504, (1.48749, 70.24)),
        (-17.0056, d13, None),
        (1.399, 0.0637, (1.68893, 31.08)),
        (0.6822, 0.3228, None),  # 15
        (-0.7893, 0.0543, (1.72825, 28.46)),
        (3.569, 0.3241, (1.497, 81.61)),
        (-1.0635, 0.0098, None),
        (128.9657, 0.2999, (1.7725, 49.6)),
        (-1.3701, d20, None),  # 20
        (4.6732, 0.2112, (1.804, 46.58)),
        (-4.1682, 0.3967, None),
        (INF, 1.4106, (1.51633, 64.14)),
        (INF, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9772477B2/example-3")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
print(json.dumps(out))
