"""US9915811B2/table-47: zoom lens, 17 elements, 28.7 to 43.87 mm, f/4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d9, d17, d24, d32
    1: (28.7, 4.6, 45.3, 22.663, 5.07, 25.477, 67.499475),
    2: (35.0, 4.6, 39.0, 12.979, 9.214, 16.534, 76.443007),
    3: (43.87, 4.6, 32.4, 5.314, 15.555, 5.82, 87.158251),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 2.545e-06, -3.779e-10, -1.557e-13, -2.334e-15),
    29: (0.0, -3.479e-06, 1.487e-09, -6.826e-12, 4.835e-14),
}  # fmt: skip


def rows(d9, d17, d24, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (64.035, 2.05, (1.816, 46.6)),  # 1
        (27.2, 0.2, (1.52972, 42.7)),
        (22.725, 7.81, None),
        (50.349, 1.69, (1.6968, 55.5)),
        (28.771, 10.29, None),  # 5
        (-75.682, 2.0, (1.618, 63.4)),
        (47.104, 6.03, None),
        (55.387, 8.41, (1.56732, 42.8)),
        (-115.424, d9, None),
        (64.953, 3.02, (1.72825, 28.5)),  # 10
        (137.231, 2.45, None),
        (125.689, 1.5, (1.80518, 25.4)),
        (29.943, 6.55, (1.5927, 35.3)),
        (-157.141, 6.38, None),
        (63.925, 3.94, (1.497, 81.6)),  # 15
        (-126.239, 1.63, None),
        (INF, d17, None),  # 17: stop
        (-81.989, 1.5, (1.83481, 42.7)),
        (35.152, 4.87, (1.6398, 34.5)),
        (-56.288, 0.73, None),  # 20
        (-173.24, 1.5, (1.801, 35)),
        (73.769, 0.87, None),
        (63.476, 2.4, (1.69895, 30.1)),
        (317.385, d24, None),
        (35.772, 6.55, (1.6516, 58.5)),  # 25
        (-2500.0, 1.53, (1.72916, 54.7)),
        (21.95, 12.15, (1.497, 81.6)),
        (-50.109, 0.75, None),
        (-4801.325, 0.3, (1.52972, 42.7)),
        (-4801.325, 1.59, (1.834, 37.2)),  # 30
        (40.334, 6.6, (1.48749, 70.2)),
        (-143.721, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9915811B2/table-47")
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
