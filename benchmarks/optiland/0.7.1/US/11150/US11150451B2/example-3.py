"""US11150451B2/example-3: zoom lens, 14 elements, 51.49 to 242.46 mm, f/4.49 to 6.35. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d21, d25
    1: (51.49, 4.49, 16.0, 2.623, 29.11, 21.608, 19.71979),
    2: (146.98, 5.35, 5.5, 30.816, 11.057, 10.801, 43.124744),
    3: (242.46, 6.35, 3.4, 37.312, 1.75, 2.284, 70.636989),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, -7.74297e-06, -3.79343e-09, 1.13866e-11, -1.06621e-13),
}  # fmt: skip


def rows(d5, d12, d21, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (62.50796, 3.877, (1.5168, 63.9)),  # 1
        (160.826, 0.15, None),
        (60.9327, 2.0, (1.8919, 37.1)),
        (35.47039, 7.429, (1.49782, 82.6)),
        (-263.78226, d5, None),  # 5
        (143.24691, 1.5, (1.49782, 82.6)),
        (45.94533, 2.613, None),
        (-93.19985, 1.5, (1.755, 52.3)),
        (98.93609, 2.6, None),
        (-59.00326, 1.5, (1.755, 52.3)),  # 10
        (49.53829, 3.099, (1.80809, 22.7)),
        (-395.65819, d12, None),
        (INF, 1.0, None),  # 13: stop
        (26.4, 4.435, (1.61557, 64.2)),
        (-108.15758, 1.5, (1.65055, 33)),  # 15
        (1060.5067, 14.393, None),
        (131.84354, 1.5, (2.001, 29.1)),
        (23.34947, 3.867, (1.49782, 82.6)),
        (-62.51733, 0.405, None),
        (73.9824, 2.633, (1.7632, 29.5)),  # 20
        (-140.65166, d21, None),
        (-69.02433, 2.77, (1.85895, 22.7)),
        (-32.89941, 4.169, None),
        (-26.76944, 1.5, (1.7725, 49.6)),
        (105.64282, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11150451B2/example-3")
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
