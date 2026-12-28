"""US11137586B2/embodiment-7: zoom lens, 25 elements, 10 to 400 mm, f/2.1 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 29

POSITIONS = {  # focal length, F-number, half field, d13, d19, d21, d24, d28
    1: (10.0, 2.1, 28.81, 0.48, 4.06, 123.36, 14.95, 5.61),
    2: (65.0, 2.09, 4.84, 92.42, 8.29, 16.81, 27.67, 3.26),
    3: (400.0, 4.0, 0.79, 121.54, 3.8, 16.94, 1.8, 4.37),
}

ASPHERES = {  # surface: K, A4, A6, A8
    21: (-6773710000000000.0, -3.77917e-06, -3.26883e-09, -1.3112e-11),
}  # fmt: skip


def rows(d13, d19, d21, d24, d28):
    """Surfaces 1 to 48: radius, thickness, (index, Abbe number)."""
    return [
        (-359.39541, 2.5, (1.756998, 47.82)),  # 1
        (396.5973, 3.48827, None),
        (3117.01401, 2.5, (1.800999, 34.97)),
        (428.50284, 10.30551, (1.53775, 74.7)),
        (-298.82473, 0.2, None),  # 5
        (308.22527, 11.08859, (1.43387, 95.1)),
        (-319.83576, 9.00507, None),
        (206.78083, 7.06825, (1.43387, 95.1)),
        (902.40762, 0.2, None),
        (165.75914, 8.02404, (1.43387, 95.1)),  # 10
        (654.0641, 0.2, None),
        (127.26368, 8.35035, (1.43875, 94.66)),
        (366.19607, d13, None),
        (145.26698, 1.0, (1.882997, 40.76)),
        (20.06738, 8.38561, None),  # 15
        (-71.49829, 0.9, (1.816, 46.62)),
        (143.171, 0.7, None),
        (64.30732, 6.38901, (1.808095, 22.76)),
        (-50.80997, d19, None),
        (-58.23395, 1.5, (1.816, 46.62)),  # 20
        (-1675656.6535, d21, None),
        (-45.236, 1.3, (1.729157, 54.68)),
        (72.15046, 3.80394, (1.84666, 23.78)),
        (21853.29495, d24, None),
        (-222.66178, 4.62793, (1.607379, 56.81)),  # 25
        (-52.20061, 0.15, None),
        (163.221, 4.61915, (1.518229, 58.9)),
        (-121.1114, d28, None),
        (INF, 1.0, None),  # 29: stop
        (40.23219, 8.82919, (1.48749, 70.23)),  # 30
        (-88.68244, 1.5, (1.800999, 34.97)),
        (337.95041, 0.15, None),
        (24.49251, 7.8171, (1.48749, 70.23)),
        (147.58114, 1.5, (1.882997, 40.76)),
        (22.56434, 39.7, None),  # 35
        (507.25144, 5.75009, (1.575006, 41.5)),
        (-36.97174, 0.2, None),
        (113.61656, 1.2, (1.816, 46.62)),
        (19.50969, 8.03088, (1.517417, 52.43)),
        (-93.99984, 0.2, None),  # 40
        (26.83452, 5.64769, (1.496999, 81.54)),
        (-141.82981, 1.2, (1.882997, 40.76)),
        (32.89802, 1.0, None),
        (19.84821, 2.85682, (1.517417, 52.43)),
        (34.69, 3.8, None),  # 45
        (INF, 33.0, (1.60859, 46.44)),
        (INF, 13.2, (1.5168, 64.17)),
        (INF, 8.9, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11137586B2/embodiment-7")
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
