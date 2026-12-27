"""US11988821B2/example-2: zoom lens, 28 elements, 19.702 to 44.94 mm, f/2.75 to 2.76. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 30

POSITIONS = {  # focal length, F-number, d18, d27, d29, d35
    1: (19.702, 2.75, 1.001, 8.587, 22.678, 21.893),
    2: (44.94, 2.76, 49.162, 1.413, 2.124, 1.46),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, 8.2863147e-06, -1.0699488e-08, 1.6156135e-11, -2.0288522e-14, 1.9529821e-17, -1.3355445e-20, 6.0629404e-24, -1.6300995e-27, 1.9659586e-31),
    3: (0.0, -6.5000422e-06, 4.7883935e-10, 1.7740304e-11, -9.82192e-14, 3.1507628e-16, -6.2534112e-19, 7.4961653e-22, -4.9754483e-25, 1.4036586e-28),
    13: (0.0, 8.044006e-07, -7.24103e-10, 6.1578322e-12, -2.6690745e-14, 7.2248068e-17, -1.2195944e-19, 1.2377697e-22, -6.8884444e-26, 1.6118994e-29),
    31: (0.0, -3.8924522e-08, -5.977882e-09, 1.2824965e-10, -1.5021133e-12, 1.0629716e-14, -4.6388259e-17, 1.2223547e-19, -1.7838289e-22, 1.1073111e-25),
}  # fmt: skip


def rows(d18, d27, d29, d35):
    """Surfaces 1 to 51: radius, thickness, (index, Abbe number)."""
    return [
        (369.08957, 2.4, (1.801, 34.97)),  # 1
        (32.18055, 14.501, None),
        (49.91382, 2.4, (1.90366, 31.31)),
        (38.01085, 12.672, None),
        (-252.25586, 1.65, (1.902, 25.26)),  # 5
        (125.23461, 7.905, None),
        (-61.2949, 1.66, (1.48749, 70.24)),
        (153.44826, 6.128, (1.84666, 23.78)),
        (-166.95556, 0.12, None),
        (138.54284, 5.782, (1.738, 32.33)),  # 10
        (-304.3436, 1.849, None),
        (-1551.95104, 6.598, (1.497, 81.54)),
        (-80.06772, 13.124, None),
        (109.55406, 1.74, (1.84666, 23.78)),
        (55.77936, 14.691, (1.437, 95.1)),  # 15
        (-73.42054, 1.272, None),
        (-875.20467, 5.099, (1.53775, 74.7)),
        (-85.19735, d18, None),
        (81.56352, 1.0, (1.59282, 68.62)),
        (27.98351, 5.059, None),  # 20
        (-869.80005, 1.0, (1.72916, 54.67)),
        (63.0168, 0.126, None),
        (39.41829, 5.061, (1.72825, 28.46)),
        (-181.98651, 1.0, (1.72916, 54.67)),
        (379.78698, 2.637, None),  # 25
        (-51.44051, 1.0, (1.90043, 37.37)),
        (677.79159, d27, None),
        (293.52217, 3.177, (1.497, 81.64)),
        (-87.26067, d29, None),
        (INF, 1.2, None),  # 30: stop
        (72.15509, 7.814, (1.801, 34.97)),
        (-59.2298, 0.59, None),
        (-67.86056, 5.684, (1.55298, 55.07)),
        (-32.15984, 0.9, (1.8707, 40.73)),
        (-780.8169, d35, None),  # 35
        (292.68494, 3.586, (1.58144, 40.75)),
        (-103.38822, 0.594, None),
        (64.86158, 1.27, (1.5927, 35.31)),
        (29.50569, 11.516, (1.59282, 68.62)),
        (-75.10364, 0.592, None),  # 40
        (114.35034, 6.509, (1.53775, 74.7)),
        (-46.41439, 1.17, (1.90043, 37.37)),
        (39.97656, 1.502, None),
        (47.65769, 12.136, (1.5186, 69.89)),
        (-29.86784, 1.0, (1.834, 37.17)),  # 45
        (-129.2866, 1.527, None),
        (150.48102, 1.1, (1.91082, 35.25)),
        (31.39941, 8.159, (1.6398, 34.47)),
        (-179.51431, 2.0, None),
        (INF, 2.62, (1.5168, 64.2)),  # 50
        (INF, 38.927, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11988821B2/example-2")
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
