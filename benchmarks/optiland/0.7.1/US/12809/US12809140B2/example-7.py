"""US12809140B2/example-7: zoom lens, 16 elements, 48.49 to 127.98 mm, f/2.88 to 2.9. Optiland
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

POSITIONS = {  # focal length, F-number, d5, d7, d12, d20, d25
    1: (48.49, 2.88, 1.9953, 6.235, 23.666, 1.9998, 4.4222),
    2: (74.64, 2.88, 22.8442, 7.0919, 14.0388, 2.8807, 9.3045),
    3: (127.98, 2.9, 42.3768, 7.6207, 2.9824, 4.0054, 21.0287),
}

ASPHERES = {  # surface: K, A4, A5, ... A16
    6: (0.0, -5.6651024e-07, 0.0, -1.2057743e-09, 0.0, 2.2107233e-12, 0.0, -2.4405714e-14, 0.0, 6.1112587e-17, 0.0, -7.6858372e-20, 0.0, -1.656369e-22),
    7: (0.0, -3.3599707e-06, 0.0, -2.0270238e-09, 0.0, 5.195866e-12, 0.0, -6.8015753e-14, 0.0, 3.917478e-16, 0.0, -1.1937971e-18, 0.0, 1.3560795e-21),
    14: (0.0, -1.8523361e-05, 1.8107805e-07, -2.4543293e-08, -4.2600814e-10, 4.3236134e-11, 3.5028685e-12, -4.3258725e-13, -2.9605732e-14, 9.4196765e-17, -6.8458961e-17, 9.4716662e-18, 5.5180691e-19, -6.6144571e-20),
    15: (0.0, 8.9791788e-06, 6.2415642e-08, -1.0705179e-08, -7.4280063e-11, -5.5563555e-12, 7.8119116e-13, -1.1607242e-13, 4.390859e-15, -1.0261805e-15, -7.4035685e-17, 6.7994496e-19, 7.6977166e-19, -4.9471477e-20),
    26: (0.0, 1.0794134e-05, 0.0, 4.6472913e-09, 0.0, -1.1425699e-10, 0.0, 9.0056138e-13, 0.0, -1.0057226e-15, 0.0, -9.6114159e-18, 0.0, 2.9917974e-20),
    27: (0.0, 9.6966926e-06, 0.0, 1.0727208e-08, 0.0, -1.3872361e-10, 0.0, 8.2740961e-13, 0.0, 4.7239237e-16, 0.0, -1.6088634e-17, 0.0, 3.9723074e-20),
}  # fmt: skip


def rows(d5, d7, d12, d20, d25):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (101.6288, 2.2698, (1.57501, 41.5)),  # 1
        (43.4976, 7.153, (1.497, 81.54)),
        (142.5938, 0.1998, None),
        (81.0671, 5.4998, (1.43875, 94.66)),
        (889.1019, d5, None),  # 5
        (25.9659, 4.3763, (1.88202, 37.22)),
        (44.0877, d7, None),
        (118.9783, 1.2998, (1.72916, 54.68)),
        (17.9567, 10.3418, None),
        (-36.7929, 3.4496, (1.68893, 31.07)),  # 10
        (-18.8855, 1.0, (1.804, 46.53)),
        (-167.9044, d12, None),
        (INF, 1.2998, None),  # 13: stop
        (44.251, 5.2821, (1.4971, 81.56)),
        (-39.0192, 0.1998, None),  # 15
        (58.2112, 9.005, (1.43875, 94.66)),
        (-25.0, 1.1803, (2.1042, 17.02)),
        (-31.0391, 0.0999, None),
        (133.7621, 4.8292, (1.497, 81.54)),
        (-34.5458, d20, None),  # 20
        (-118.1317, 4.5002, (1.98613, 16.48)),
        (-43.6248, 0.9598, (1.72916, 54.68)),
        (19.0939, 5.2625, None),
        (-29.9949, 0.9998, (1.5168, 64.2)),
        (-84.2491, d25, None),  # 25
        (217.4563, 6.2337, (1.58913, 61.25)),
        (-29.1078, 8.3491, None),
        (-23.2387, 1.0998, (1.94595, 17.98)),
        (-28.598, 18.3171, None),
        (INF, 2.85, (1.54763, 54.98)),  # 30
        (INF, 1.0154, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12809140B2/example-7")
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
    # From surface 29, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[28:-1])
    )
print(json.dumps(out))
