"""US9261684B2/example-3: zoom lens, 28 elements, 8.52 to 877.32 mm, f/1.76 to 4.59. Optiland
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

POSITIONS = {  # focal length, F-number, d10, d20, d22, d29
    1: (8.52, 1.76, 1.83, 299.7, 3.16, 3.02),
    2: (19.78, 1.76, 68.39, 198.05, 28.68, 12.61),
    3: (877.32, 4.59, 197.28, 2.06, 1.04, 107.34),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    11: (-28085772.0, -1.3375542e-06, -1.2777185e-07, 8.3387849e-08, -5.8228695e-09, 3.8723993e-10, -4.9876871e-11, 3.5365431e-12, -3.6996363e-14, -6.0224988e-15, 1.137382e-16, 1.1235964e-17, -5.1439336e-19, 6.9310481e-21, -1.6847737e-23),
    21: (-3.9662887, -1.3193425e-06, -8.0284404e-08, 1.7166267e-08, -1.1586681e-09, 1.5739909e-11, 1.3013656e-12, -6.9180995e-14, 2.0739819e-15, -5.8848365e-17, 5.6046411e-19, 4.0134982e-20, -1.5399791e-21, 2.0818993e-23, -9.9835662e-26),
    29: (-236.81504, -1.5899746e-06, -2.8400273e-07, 7.6188282e-08, -6.4041905e-09, 3.0694404e-10, -8.4592142e-12, 1.4978477e-13, -2.0621754e-15, 1.2772896e-17, 1.005088e-18, -7.1943407e-20, 2.6096353e-21, -4.7404073e-23, 3.3165061e-25),
}  # fmt: skip


def rows(d10, d20, d22, d29):
    """Surfaces 1 to 57: radius, thickness, (index, Abbe number)."""
    return [
        (23748.0487, 4.4, (1.834, 37.16)),  # 1
        (391.2863, 4.05, None),
        (390.2945, 25.37, (1.43387, 95.2)),
        (-582.9619, 25.21, None),
        (440.0826, 15.84, (1.43387, 95.2)),  # 5
        (-2069.3724, 0.12, None),
        (275.7598, 19.55, (1.43387, 95.2)),
        (13879.8234, 2.0, None),
        (175.764, 14.54, (1.43875, 94.93)),
        (333.6143, d10, None),  # 10
        (-16789.6372, 3.0, (2.001, 29.13)),
        (52.1516, 8.42, None),
        (-118.9342, 2.0, (1.816, 46.62)),
        (41.5348, 9.27, (1.80809, 22.76)),
        (-174.9293, 2.73, None),  # 15
        (-73.4453, 6.16, (1.80809, 22.76)),
        (-33.912, 2.0, (1.83763, 43.08)),
        (176.8239, 0.57, None),
        (130.8223, 4.23, (1.48749, 70.23)),
        (-426.5091, d20, None),  # 20
        (269.6225, 10.65, (1.59198, 63.69)),
        (-169.1454, d22, None),
        (106.3269, 16.61, (1.43875, 94.93)),
        (-200.6201, 3.0, (1.84666, 23.78)),
        (1153.5198, 2.73, None),  # 25
        (271.5561, 13.53, (1.43387, 95.2)),
        (-120.2776, 0.06, None),
        (289.5996, 5.78, (1.43875, 94.93)),
        (-406.9004, d29, None),
        (INF, 6.52, None),  # 30: stop
        (-95.2378, 2.53, (1.79738, 47.51)),
        (43.0321, 1.45, None),
        (35.0863, 4.38, (1.84666, 23.88)),
        (58.7013, 4.65, None),
        (178.5166, 1.2, (1.8427, 33.84)),  # 35
        (71.4508, 0.39, None),
        (59.8331, 2.21, (1.83404, 26.43)),
        (46.6298, 0.34, None),
        (46.3935, 8.36, (1.45206, 64.95)),
        (33.0549, 2.24, None),  # 40
        (46.7775, 5.37, (1.87888, 28.45)),
        (1054.7137, 3.19, None),
        (INF, 47.0, (1.70154, 41.24)),
        (INF, 3.0, None),
        (102.7025, 1.2, (1.91388, 36.47)),  # 45
        (32.8205, 0.68, None),
        (34.7166, 19.5, (1.48749, 70.23)),
        (-1306.7277, 2.87, None),
        (108.1859, 2.54, (1.8824, 38.67)),
        (96.2512, 11.17, (1.497, 81.54)),  # 50
        (-37.4994, 0.16, None),
        (100.2349, 6.71, (1.48749, 70.23)),
        (-38.3185, 1.2, (1.83424, 43.99)),
        (-151.0537, 0.2, None),
        (INF, 33.0, (1.60863, 46.6)),  # 55
        (INF, 13.2, (1.51633, 64.14)),
        (INF, 19.03, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9261684B2/example-3")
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
    # From surface 54, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[53:-1])
    )
print(json.dumps(out))
