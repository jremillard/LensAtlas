"""US9798123B2/table-9: zoom lens, 16 elements, 18.54 to 194 mm, f/3.6 to 6.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d14, d20, d23, d28
    1: (18.54, 3.6, 39.4, 2.205, 24.656, 2.665, 7.64, 38.405398),
    2: (50.71, 4.8, 15.3, 26.783, 12.306, 3.038, 3.596, 61.115834),
    3: (194.0, 6.3, 4.1, 51.799, 2.0, 3.022, 2.0, 89.331264),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, 1.177e-05, 2.828e-09, 0.0, 0.0),
    24: (0.0, -2.175e-05, 4.22e-08, -1.076e-09, 0.0),
    25: (0.0, 1.317e-05, 4.759e-08, -8.808e-10, -3.995e-13),
}  # fmt: skip


def rows(d5, d14, d20, d23, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (112.45, 1.96, (1.85478, 24.8)),  # 1
        (61.367, 8.225, (1.497, 81.6)),
        (-4190.847, 0.1, None),
        (60.029, 5.948, (1.7432, 49.3)),
        (222.877, d5, None),  # 5
        (53.278, 1.3, (1.83481, 42.7)),
        (14.574, 6.374, None),
        (-39.158, 1.5, (1.83481, 42.7)),
        (31.847, 0.1, None),
        (25.689, 5.694, (1.84666, 23.8)),  # 10
        (-57.592, 1.184, None),
        (-23.847, 0.8, (1.804, 46.6)),
        (56.234, 2.474, (1.84666, 23.8)),
        (-263.337, d14, None),
        (INF, 2.779, None),  # 15: stop
        (16.66, 3.943, (1.55332, 71.7)),
        (88.163, 0.1, None),
        (23.945, 1.0, (1.883, 40.8)),
        (11.497, 5.375, (1.497, 81.6)),
        (-68.734, d20, None),  # 20
        (-30.574, 1.26, (1.741, 52.7)),
        (18.594, 3.306, (1.883, 40.8)),
        (1646.635, d23, None),
        (49.347, 5.057, (1.4971, 81.6)),
        (-24.804, 0.1, None),  # 25
        (232.936, 4.651, (1.64769, 33.8)),
        (-21.935, 1.0, (1.85026, 32.3)),
        (116.467, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9798123B2/table-9")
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
