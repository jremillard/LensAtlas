"""US12663622B2/example-4: zoom lens, 18 elements, 15.598 to 28.847 mm, f/4.14 to 5.75. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d8, d21, d25, d29
    1: (15.5979, 4.14018, 55.1198, 20.7934, 2.8127, 6.8185, 14.3793),
    2: (21.2237, 4.81716, None, 10.4149, 2.1447, 8.3103, 20.7805),
    3: (28.8472, 5.75437, None, 2.948, 1.548, 8.5064, 31.4831),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.715825, 1.05161e-05, -3.09736e-07, 2.94723e-09, -1.9365e-11, 6.35702e-14, -8.63961e-17),
    4: (-0.97888, 5.61681e-05, -8.03315e-07, 1.34503e-08, -1.35345e-10, 6.64907e-13, -1.29626e-15),
    18: (0.0, -6.58156e-05, 2.97967e-08, 4.04693e-10, 2.63005e-11, 0.0, 0.0),
    19: (0.0, 1.30499e-06, -1.15348e-07, -2.18299e-09, 5.65877e-12, -4.6406e-14, 0.0),
}  # fmt: skip


def rows(d8, d21, d25, d29):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (48.7596, 1.5, (1.8042, 46.5)),  # 1
        (16.6063, 4.5479, None),
        (22.9298, 3.4, (1.5338, 55.6)),
        (10.7769, 8.9893, None),
        (-58.95, 1.2, (1.55032, 75.5)),  # 5
        (40.0497, 0.3921, None),
        (27.3244, 5.2686, (1.67179, 32.5)),
        (-75.5643, d8, None),
        (INF, 1.4, None),  # 9: stop
        (16.9039, 1.5, (1.77468, 49.6)),  # 10
        (7.3698, 0.01, (1.56732, 42.8)),
        (7.3698, 6.2446, (1.70096, 40.5)),
        (-21.2011, 0.666, None),
        (-16.2531, 0.6, (2.001, 29.1)),
        (15.8156, 0.01, (1.56732, 42.8)),  # 15
        (15.8156, 3.3248, (1.497, 81.6)),
        (-62.2472, 0.2, None),
        (53.445, 6.1513, (1.55332, 71.7)),
        (-13.0657, 0.2, None),
        (3820.627, 1.97, (1.80859, 21.2)),  # 20
        (-48.9465, d21, None),
        (85.6704, 3.8848, (1.94595, 18)),
        (-30.0147, 0.01, (1.56732, 42.8)),
        (-30.0147, 0.6, (1.92119, 24)),
        (21.9594, d25, None),  # 25
        (-72.5215, 7.6236, (1.497, 81.6)),
        (-13.4325, 0.01, (1.56732, 42.8)),
        (-13.4325, 1.2, (1.80977, 39.1)),
        (-34.8268, d29, None),
        (INF, 2.1, (1.5168, 64.2)),  # 30
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12663622B2/example-4")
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
