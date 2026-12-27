"""US8164674B2/example-4: zoom lens, 9 elements, 5.042 to 48.615 mm, f/2.87 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d3, d8, d14, d16, d20
    1: (5.04198, 2.86665, 40.35, 0.3, 13.26587, 2.06373, 3.98036, 0.38329),
    2: (15.62788, 4.8262, None, 7.62161, 6.63986, 12.64827, 2.02562, 0.4051),
    3: (48.61538, 6.0, None, 16.97403, 0.9997, 17.92436, 1.94496, 0.42115),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 2.4255e-05, -1.6024e-07, 1.0292e-08, 0.0),
    3: (0.0, 6.5739e-06, 6.4429e-08, -2.5473e-09, 0.0),
    4: (0.0, -4.7468e-05, -7.0879e-06, 1.8324e-07, -1.3494e-09),
    5: (0.0, 2.3209e-04, -5.5503e-06, -2.6484e-07, 0.0),
    8: (0.0, -4.6306e-04, -3.6484e-06, 1.3207e-07, 0.0),
    10: (0.0, -2.4582e-04, -4.7771e-06, 1.1377e-06, 0.0),
    11: (0.0, 1.1581e-03, 5.9424e-06, 5.6155e-06, 0.0),
    15: (2.2323, 1.1897e-04, -1.305e-06, -6.0952e-08, 0.0),
    16: (-1.4366, 4.9634e-04, -3.0197e-05, 4.7407e-07, 0.0),
}  # fmt: skip


def rows(d3, d8, d14, d16, d20):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (33.4995, 3.8549, (1.7432, 49.34)),  # 1
        (-24.0415, 0.102, (1.63408, 23.39)),
        (-184.2664, d3, None),
        (408.0248, 0.8, (1.85135, 40.1)),
        (6.2345, 2.8693, None),  # 5
        (-226.7782, 1.368, (1.94595, 17.98)),
        (-13.9046, 0.7, (1.7432, 49.34)),
        (48.7621, d8, None),
        (INF, 0.0, None),  # 9: stop
        (5.257, 4.1685, (1.59201, 67.02)),  # 10
        (-31.3921, 0.101, None),
        (5.7722, 1.2811, (1.497, 81.54)),
        (-8.9679, 0.5457, (1.62004, 36.26)),
        (3.7552, d14, None),
        (22.6097, 2.5873, (1.52542, 55.78)),  # 15
        (-14.3688, d16, None),
        (INF, 0.4, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8164674B2/example-4")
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
    # From surface 16, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[15:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
