"""US12809140B2/example-1: zoom lens, 18 elements, 48.42 to 127.79 mm, f/2.88 to 2.89. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, d5, d14, d22, d27
    1: (48.42, 2.88, 2.7071, 20.7702, 1.9999, 4.9997),
    2: (74.53, 2.88, 18.0754, 14.5243, 2.3969, 5.2928),
    3: (127.79, 2.89, 29.5806, 2.9796, 3.3398, 7.7602),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    16: (0.0, -1.2419408e-05, 5.6164927e-09, -3.626567e-11, -2.1952852e-13, 3.6696294e-16, -7.2818234e-19, -1.0418293e-20),
    17: (0.0, 1.2035504e-05, 1.0843346e-08, -4.2052493e-11, 3.749907e-14, -3.0837923e-16, -1.5237933e-18, -3.3319023e-21),
}  # fmt: skip


def rows(d5, d14, d22, d27):
    """Surfaces 1 to 34: radius, thickness, (index, Abbe number)."""
    return [
        (111.3894, 2.2498, (1.91082, 35.25)),  # 1
        (61.916, 8.1973, (1.497, 81.54)),
        (-274.7607, 0.2002, None),
        (62.3341, 8.5002, (1.43875, 94.66)),
        (-499.9508, d5, None),  # 5
        (-567.6755, 2.4999, (1.57099, 50.8)),
        (37.8542, 4.9998, None),
        (-62.3122, 1.3098, (1.497, 81.54)),
        (50.6016, 3.4998, (1.963, 24.11)),
        (289.0587, 16.1955, None),  # 10
        (-64.8481, 1.1002, (1.58913, 61.13)),
        (864.0494, 1.6295, None),
        (-57.8552, 1.0002, (1.5168, 64.2)),
        (356.821, d14, None),
        (INF, 1.2998, None),  # 15: stop
        (43.377, 6.3526, (1.4971, 81.56)),
        (-43.1162, 2.7054, None),
        (95.205, 8.1432, (1.43875, 94.66)),
        (-24.9998, 1.0101, (1.56732, 42.82)),
        (-31.3338, 0.1, None),  # 20
        (-3866.5265, 4.3181, (1.497, 81.54)),
        (-41.006, d22, None),
        (-155.8406, 3.7939, (1.83481, 42.74)),
        (-31.9858, 0.9598, (1.72047, 34.71)),
        (33.0734, 8.3679, None),  # 25
        (-80.4775, 0.9998, (1.8515, 40.78)),
        (51.6572, d27, None),
        (58.8331, 4.8108, (1.80518, 25.42)),
        (-60.4693, 10.0, None),
        (-71.0811, 5.5098, (1.48749, 70.24)),  # 30
        (-21.5513, 1.0002, (1.95375, 32.32)),
        (-51.2427, 20.054, None),
        (INF, 2.85, (1.54763, 54.98)),
        (INF, 1.0219, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12809140B2/example-1")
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
    # From surface 32, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[31:-1])
    )
print(json.dumps(out))
