"""US9250423B2/embodiment-4: zoom lens, 12 elements, 45.4 to 144 mm, f/4.16 to 5.76. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d3, d8, d16, d18, d20
    1: (45.4004, 4.16038, 13.4388, 6.1809, 17.406, 1.5348, 17.1221, 0.45),
    2: (80.8563, 5.2426, 7.5382, 21.4764, 7.6009, 4.3295, 16.7857, 7.7966),
    3: (144.0003, 5.75634, 4.2739, 44.1811, 0.6869, 2.3574, 20.4688, 12.9996),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 1.25359e-05, -8.52468e-09, -9.66856e-11, 2.43778e-13),
    16: (0.0, 1.30246e-05, -2.51365e-07, 9.13729e-09, -1.07104e-10),
}  # fmt: skip


def rows(d3, d8, d16, d18, d20):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (56.732, 1.1, (1.8061, 33.3)),  # 1
        (35.0922, 4.023, (1.56384, 60.8)),
        (-333.4923, d3, None),
        (-158.762, 0.7, (1.8061, 33.3)),
        (16.1697, 2.2053, (1.94595, 18)),  # 5
        (49.7377, 1.1474, None),
        (-58.5099, 0.7, (1.72825, 28.3)),
        (77.0265, d8, None),
        (20.7792, 3.0547, (1.80998, 40.9)),
        (-114.8753, 0.6336, None),  # 10
        (13.9442, 3.505, (1.72916, 54.7)),
        (-116.7351, 1.4505, (2.001, 29.1)),
        (11.2704, 3.6496, None),
        (INF, 2.2246, None),  # 14: stop
        (22.3752, 2.3917, (1.5176, 63.5)),  # 15
        (-83.7427, d16, None),
        (39.0639, 0.6, (1.7725, 49.6)),
        (17.2183, d18, None),
        (-21.5451, 0.7, (1.48749, 70.4)),
        (-46.1035, d20, None),  # 20
        (-65.376, 2.1896, (1.84666, 23.8)),
        (-27.5587, 18.9311, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9250423B2/embodiment-4")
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
