"""US11209610B2/example-6: zoom lens, 20 elements, 102.52 to 194.78 mm, f/5.76 to 5.75. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d5, d13, d18
    1: (102.52, 5.76, 14.8, 1.2, 24.36, 21.0),
    2: (153.78, 5.76, 9.8, 19.32, 12.11, 15.13),
    3: (194.78, 5.75, 7.7, 27.17, 1.99, 17.41),
}

ASPHERES = {  # surface: K, A4, A5, ... A16
    32: (0.0, -8.4768956e-06, -1.264239e-06, 4.1390696e-07, -2.5930734e-08, -9.0983594e-09, 1.2342334e-09, 7.5831031e-11, -1.8348677e-11, 1.0992864e-13, 1.1237595e-13, -4.8104641e-15, -1.0156062e-16, 6.6677311e-18),
    33: (0.0, -4.1961367e-06, 5.6648061e-07, -2.4534523e-07, 6.0813017e-08, -4.0594202e-09, -8.8637154e-10, 1.3962742e-10, 8.716102e-13, -1.1237653e-12, 3.7149899e-14, 3.6600925e-15, -2.6171352e-16, 4.5430182e-18),
}  # fmt: skip


def rows(d5, d13, d18):
    """Surfaces 1 to 37: radius, thickness, (index, Abbe number)."""
    return [
        (79.0533, 5.9917, (1.43875, 94.66)),  # 1
        (2287.7954, 0.1, None),
        (76.8989, 1.52, (1.62313, 35.69)),
        (39.9986, 8.7221, (1.48749, 70.24)),
        (353.7822, d5, None),  # 5
        (234.9973, 5.1554, (1.801, 34.97)),
        (-56.633, 1.11, (1.58144, 40.75)),
        (27.9568, 5.2583, None),
        (-100.2389, 1.01, (1.48749, 70.24)),
        (35.7441, 3.7, (1.8772, 26.23)),  # 10
        (141.027, 4.6859, None),
        (-32.063, 0.8299, (1.76941, 51.06)),
        (-63.8828, d13, None),
        (-453.2046, 2.2499, (1.92286, 18.9)),
        (-85.3378, 0.1926, None),  # 15
        (434.8843, 2.9099, (1.603, 65.44)),
        (-64.4287, 0.7499, (1.95906, 17.47)),
        (-201.9751, d18, None),
        (INF, 0.2, None),  # 19: stop
        (21.168, 5.8999, (1.43875, 94.66)),  # 20
        (542.2095, 0.15, None),
        (23.6461, 3.2999, (1.48749, 70.24)),
        (68.5093, 0.5499, None),
        (283.247, 0.62, (1.816, 46.62)),
        (13.6985, 6.0101, (1.48749, 70.24)),  # 25
        (215.9297, 4.3001, None),
        (195.4255, 4.4001, (1.64769, 33.79)),
        (-19.3651, 0.6499, (1.618, 63.33)),
        (35.1084, 2.1001, None),
        (-129.1386, 0.6099, (1.91082, 35.25)),  # 30
        (100.007, 6.1884, None),
        (35.6112, 6.641, (1.51633, 64.06)),
        (-39.2169, 12.9832, None),
        (-23.5969, 1.0, (1.48749, 70.24)),
        (-50.915, 57.0994, None),  # 35
        (INF, 3.2, (1.5168, 64.2)),
        (INF, 1.0476, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11209610B2/example-6")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 35, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[34:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
