"""US8488253B2/embodiment-4: zoom lens, 29 elements, 10 to 590.61 mm, f/1.8 to 3.63. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 39

POSITIONS = {  # focal length, F-number, half field, d18, d27, d38, d56
    1: (10.0, 1.8, 28.81, 2.0, 239.71, 3.5, 9.99076),
    2: (24.81, 1.8, 12.5, 72.0, 160.59, 12.62, 10.010673),
    3: (66.23, 1.8, 4.75, 117.0, 101.5, 26.71, 10.037116),
    4: (325.0, 2.0, 0.97, 153.3, 31.0, 60.9, 10.059725),
    5: (590.61, 3.63, 0.53, 159.5, 2.99, 82.72, 9.956491),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (-1.32497, 3.88103e-10, -1.90763e-14, 6.0957e-17, -8.18397e-21, 3.57731e-25),
}  # fmt: skip


def rows(d18, d27, d38, d56):
    """Surfaces 1 to 56: radius, thickness, (index, Abbe number)."""
    return [
        (-2350.524, 17.0, (1.60311, 60.6)),  # 1
        (-460.033, 10.29, None),
        (-1487.959, 4.5, (1.6968, 55.5)),
        (232.002, 0.18, None),
        (186.833, 16.0, (1.80809, 22.8)),  # 5
        (373.507, 24.72, None),
        (-251.578, 4.48, (1.7725, 49.6)),
        (675.623, 1.54, None),
        (329.716, 34.0, (1.60311, 60.6)),
        (-239.056, 0.28, None),  # 10
        (335.084, 4.34, (1.84666, 23.8)),
        (161.47, 3.33, None),
        (180.933, 29.0, (1.43387, 95.1)),
        (-1007.581, 11.0, None),
        (244.71, 19.0, (1.43387, 95.1)),  # 15
        (-4667.505, 0.28, None),
        (142.602, 19.0, (1.497, 81.5)),
        (370.276, d18, None),
        (125.846, 2.0, (1.83481, 42.7)),
        (50.861, 7.45, None),  # 20
        (-111.873, 1.9, (1.816, 46.6)),
        (81.295, 5.5, None),
        (-65.76, 1.9, (1.816, 46.6)),
        (87.235, 8.32, (1.92286, 21.3)),
        (-79.376, 0.67, None),  # 25
        (-89.729, 2.2, (1.883, 40.8)),
        (-408.148, d27, None),
        (-453.539, 10.5, (1.5924, 68.3)),
        (-84.689, 0.2, None),
        (310.071, 9.0, (1.48749, 70.2)),  # 30
        (-162.832, 4.25, None),
        (-80.0, 2.5, (1.72047, 34.7)),
        (-120.0, 0.2, None),
        (110.608, 2.5, (1.84666, 23.9)),
        (71.952, 10.0, (1.497, 81.5)),  # 35
        (29725.425, 0.2, None),
        (177.665, 9.0, (1.48749, 70.2)),
        (-149.331, d38, None),
        (INF, 4.5, None),  # 39: stop
        (-73.418, 1.8, (1.816, 46.6)),  # 40
        (76.284, 0.2, None),
        (37.966, 5.7, (1.80809, 22.8)),
        (109.139, 4.97, None),
        (-66.39, 2.0, (1.883, 40.8)),
        (-530.397, 30.0, (1.80518, 25.4)),  # 45
        (-143.721, 5.5, None),
        (-208.261, 5.0, (1.62041, 60.3)),
        (-72.261, 0.2, None),
        (-1120.488, 1.5, (1.834, 37.2)),
        (42.66, 10.0, (1.62041, 60.3)),  # 50
        (-53.539, 0.2, None),
        (75.978, 7.0, (1.48749, 70.2)),
        (-35.421, 1.5, (1.834, 37.2)),
        (-122.47, 5.0, None),
        (INF, 55.5, (1.51633, 64.2)),  # 55
        (INF, d56, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8488253B2/embodiment-4")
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
