"""US11650401B2/example-1: zoom lens, 30 elements, 8.254 to 990.444 mm, f/1.76 to 5.13. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 32

POSITIONS = {  # focal length, F-number, d10, d22, d24, d31
    1: (8.254, 1.76, 1.399, 312.507, 3.811, 0.903),
    2: (19.809, 1.76, 70.006, 202.094, 33.411, 13.11),
    3: (244.625, 1.94, 177.097, 66.303, 13.413, 61.808),
    4: (990.444, 5.13, 191.34, 0.755, 3.979, 122.546),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    12: (0.0, -2.0191978e-07, -8.1751007e-09, 1.6892189e-10, -2.2627205e-12, 1.773322e-14, -8.2804655e-17, 2.2540276e-19, -3.2813787e-22, 1.9634359e-25),
    24: (0.0, 1.779129e-07, -4.8036117e-10, 1.0093624e-12, -1.1288455e-15, 5.7027065e-19, 8.7658688e-23, -2.6814685e-25, 1.2885065e-28, -2.1227242e-32),
    27: (0.0, -1.6269121e-07, -7.4853607e-10, 1.7684966e-12, -2.4502625e-15, 2.0124511e-18, -9.0462985e-22, 1.4936804e-25, 3.0840606e-29, -1.1398474e-32),
}  # fmt: skip


def rows(d10, d22, d24, d31):
    """Surfaces 1 to 60: radius, thickness, (index, Abbe number)."""
    return [
        (664.41942, 4.4, (1.834, 37.18)),  # 1
        (259.43272, 3.372, None),
        (261.91743, 22.945, (1.43387, 95.18)),
        (-1842.02048, 31.132, None),
        (319.39289, 16.601, (1.43387, 95.18)),  # 5
        (9718.64874, 0.601, None),
        (252.66391, 20.611, (1.43387, 95.18)),
        (5759.75322, 0.964, None),
        (194.83284, 12.114, (1.43875, 94.94)),
        (369.56307, d10, None),  # 10
        (-726.24678, 2.0, (2.00069, 25.46)),
        (35.82739, 6.067, None),
        (-302.57116, 1.5, (1.99576, 25.91)),
        (134.91522, 4.932, None),
        (-53.57502, 1.52, (1.92378, 28.68)),  # 15
        (71.22187, 7.383, (1.93128, 26.94)),
        (-133.84745, 0.263, None),
        (320.6339, 7.031, (1.97411, 17.8)),
        (-45.60472, 1.52, (1.82467, 45.53)),
        (398.66379, 1.752, None),  # 20
        (202.05826, 3.284, (1.43875, 94.94)),
        (-338.04368, d22, None),
        (199.24853, 7.645, (1.497, 81.54)),
        (-274.55415, d24, None),
        (100.70689, 9.669, (1.437, 95.1)),  # 25
        (-3837.89568, 10.158, None),
        (213.05884, 8.584, (1.437, 95.1)),
        (-322.23495, 0.813, None),
        (136.70434, 2.0, (1.8, 29.84)),
        (60.90998, 15.602, (1.437, 95.1)),  # 30
        (-300.15592, d31, None),
        (INF, 4.145, None),  # 32: stop
        (-273.15066, 1.5, (1.7725, 49.62)),
        (71.46199, 0.12, None),
        (45.32395, 4.634, (1.80518, 25.46)),  # 35
        (85.4839, 3.984, None),
        (-75.79001, 1.5, (1.48749, 70.32)),
        (2007.26681, 6.704, None),
        (703.09361, 2.0, (1.84653, 37.15)),
        (30.22144, 8.013, (1.80518, 25.43)),  # 40
        (-94.76183, 1.291, None),
        (-55.03851, 3.0, (1.90265, 35.77)),
        (65.606, 8.342, (1.43097, 74.34)),
        (-33.43149, 8.3, None),
        (-2405.5451, 1.738, (1.57933, 67.72)),  # 45
        (1025.85467, 9.26, None),
        (67.37815, 5.753, (1.5984, 44.89)),
        (-56.80682, 0.193, None),
        (-99.15029, 2.0, (1.90265, 35.77)),
        (44.13809, 13.254, None),  # 50
        (51.63956, 6.566, (1.45873, 62.88)),
        (-56.14324, 0.586, None),
        (46.72642, 7.237, (1.48749, 70.32)),
        (-51.72163, 2.0, (1.90265, 35.77)),
        (-200.51494, 0.25, None),  # 55
        (INF, 1.0, (1.51633, 64.14)),
        (INF, 12.778, None),
        (INF, 33.0, (1.60859, 46.44)),
        (INF, 13.2, (1.51633, 64.05)),
        (INF, 5.505, None),  # 60
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11650401B2/example-1")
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
    # From surface 55, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[54:-1])
    )
print(json.dumps(out))
