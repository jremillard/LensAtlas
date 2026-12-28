"""US8670185B2/embodiment-4: zoom lens, 30 elements, 10 to 574.56 mm, f/1.8 to 3.65. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 40

POSITIONS = {  # focal length, F-number, half field, d18, d27, d39, d59
    1: (10.0, 1.8, 28.81, 1.55, 241.5, 3.5, 10.008707),
    2: (24.79, 1.8, 12.51, 71.55, 162.37, 12.62, 10.023654),
    3: (66.11, 1.8, 4.76, 116.55, 103.26, 26.74, 10.032823),
    4: (314.61, 2.0, 1.0, 152.86, 34.56, 59.13, 10.024608),
    5: (574.56, 3.65, 0.55, 159.05, 6.17, 81.32, 10.005696),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (-1.71174, -2.64439e-10, 2.97633e-14, 5.28479e-17, -8.37625e-21, 4.10664e-25),
}  # fmt: skip


def rows(d18, d27, d39, d59):
    """Surfaces 1 to 59: radius, thickness, (index, Abbe number)."""
    return [
        (-1285.981, 16.0, (1.60311, 60.6)),  # 1
        (-453.992, 28.16, None),
        (-1768.826, 4.5, (1.6968, 55.5)),
        (224.939, 1.49, None),
        (193.428, 15.0, (1.80809, 22.8)),  # 5
        (455.173, 21.75, None),
        (-242.131, 4.48, (1.7725, 49.6)),
        (974.415, 1.54, None),
        (328.024, 31.0, (1.60311, 60.6)),
        (-241.476, 0.28, None),  # 10
        (368.399, 4.34, (1.84666, 23.8)),
        (161.235, 3.31, None),
        (180.379, 26.0, (1.43387, 95.1)),
        (-1097.243, 0.28, None),
        (222.573, 18.0, (1.43387, 95.1)),  # 15
        (3816.603, 0.28, None),
        (153.559, 18.0, (1.497, 81.5)),
        (536.763, d18, None),
        (106.015, 2.0, (1.83481, 42.7)),
        (45.344, 7.96, None),  # 20
        (-96.098, 1.9, (1.816, 46.6)),
        (77.966, 6.46, None),
        (-61.975, 1.9, (1.816, 46.6)),
        (84.864, 7.47, (1.92286, 21.3)),
        (-85.438, 0.19, None),  # 25
        (-96.943, 2.2, (1.883, 40.8)),
        (-187.725, d27, None),
        (667.229, 9.0, (1.5924, 68.3)),
        (-100.146, 0.2, None),
        (181.627, 11.0, (1.48749, 70.2)),  # 30
        (-266.58, 4.67, None),
        (-92.13, 2.5, (1.72047, 34.7)),
        (-119.153, 0.2, None),
        (114.356, 2.5, (1.84666, 23.9)),
        (63.074, 0.2, None),  # 35
        (61.293, 10.0, (1.497, 81.5)),
        (693.894, 0.2, None),
        (150.756, 9.0, (1.48749, 70.2)),
        (-232.251, d39, None),
        (INF, 4.5, None),  # 40: stop
        (-72.509, 1.8, (1.816, 46.6)),
        (71.706, 0.2, None),
        (36.874, 5.7, (1.80809, 22.8)),
        (104.177, 4.97, None),
        (-74.082, 2.0, (1.883, 40.8)),  # 45
        (60.183, 30.0, (1.80518, 25.4)),
        (335.005, 5.5, None),
        (-401.052, 5.0, (1.62041, 60.3)),
        (-85.159, 0.2, None),
        (-336.524, 1.5, (1.834, 37.2)),  # 50
        (48.547, 10.0, (1.62041, 60.3)),
        (-46.006, 0.2, None),
        (149.836, 7.0, (1.48749, 70.2)),
        (-41.555, 1.5, (1.834, 37.2)),
        (-104.772, 0.2, None),  # 55
        (89.157, 5.0, (1.62041, 60.3)),
        (INF, 5.0, None),
        (INF, 55.5, (1.51633, 64.2)),
        (INF, d59, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8670185B2/embodiment-4")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
