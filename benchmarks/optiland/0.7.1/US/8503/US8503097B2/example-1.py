"""US8503097B2/example-1: zoom lens, 21 elements, 81.594 to 392.002 mm, f/4.59 to 5.87. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 28

POSITIONS = {  # focal length, F-number, d8, d15, d22, d28, d33, d36
    1: (81.5935, 4.59, 2, 53.3167, 2.9663, 23.1736, 9.1769, 54.9998),
    2: (199.3602, 5.61, 23.7622, 23.8139, 10.7068, 15.3971, 7.4489, 64.5041),
    3: (392.0025, 5.87, 28.4231, 2, 27.8599, 2.0146, 3.0225, 82.3125),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    21: (2.3063, -6.0735e-06, -5.8617e-09, 6.7417e-13, -1.7957e-14),
    29: (4.2049, -6.7013e-06, -1.529e-08, 2.1354e-11, -2.4026e-13),
}  # fmt: skip


def rows(d8, d15, d22, d28, d33, d36):
    """Surfaces 1 to 36: radius, thickness, (index, Abbe number)."""
    return [
        (131.4316, 3.3, (1.79952, 42.24)),  # 1
        (79.5641, 10.6, (1.49782, 82.52)),
        (-1117.1906, 0.1, None),
        (125.2669, 3.7, (1.49782, 82.52)),
        (226.1411, 12.7115, None),  # 5
        (97.0031, 3.0, (1.84666, 23.78)),
        (69.6269, 10.0, (1.58913, 61.16)),
        (5170.1602, d8, None),
        (281.7482, 2.0, (1.816, 46.62)),
        (55.1616, 3.8, None),  # 10
        (-253.2341, 2.0, (1.755, 52.32)),
        (33.0485, 6.65, (1.8081, 22.76)),
        (-1843.9411, 1.8, None),
        (-121.8581, 2.0, (1.816, 46.62)),
        (81.1182, d15, None),  # 15
        (44.5, 5.5, (1.64, 60.08)),
        (-500.983, 0.2, None),
        (47.5, 6.15, (1.603, 65.44)),
        (-153.9169, 2.0, (1.80518, 25.42)),
        (52.6835, 0.5, None),  # 20
        (44.6691, 4.75, (1.59201, 67.02)),
        (351.2823, d22, None),
        (229.8851, 1.8, (1.757, 47.82)),
        (19.3839, 3.95, (1.79504, 28.54)),
        (41.9378, 1.7, None),  # 25
        (306.008, 2.0, (1.755, 52.32)),
        (93.0447, 3.3, None),
        (INF, d28, None),  # 28: stop
        (40.9184, 4.75, (1.59201, 67.02)),
        (-1709.5554, 1.0, None),  # 30
        (118.3219, 5.6, (1.48749, 70.23)),
        (-25.1824, 2.0, (1.72047, 34.71)),
        (-46.7938, d33, None),
        (-31.1643, 1.5, (1.804, 46.57)),
        (37.1717, 4.9, (1.72825, 28.46)),  # 35
        (-115.4294, d36, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8503097B2/example-1")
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
