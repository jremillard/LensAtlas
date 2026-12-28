"""US8223224B2/embodiment-1: zoom lens, 28 elements, 4.5 to 63 mm, f/1.9 to 2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 33  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d20, d29, d32, d53
    1: (4.5, 1.9, 50.71, 0.46, 41.48, 11.7, 7.89659),
    2: (16.83, 1.9, 18.1, 31.36, 7.43, 14.85, 7.893159),
    3: (63.0, 2.8, 4.99, 44.52, 8.07, 1.05, 7.909138),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    1: (122.038, -3.54481e-06, 2.53837e-06, -3.22306e-08, -2.87657e-10, 8.19704e-12, -2.0766e-13, 1.05404e-14, -1.0657e-16, -2.16883e-18, 1.95302e-20),
    10: (1.40399, 9.93207e-07, 7.52699e-07, 2.14919e-08, -4.30444e-10, -5.88837e-12, -3.69752e-13, -1.27999e-14, 9.22352e-16, -1.61555e-18, -2.33283e-19),
    13: (-5.7153, -8.98702e-07, 5.22731e-07, -9.12604e-09, 2.512e-10, 8.80536e-12, 3.97465e-13, -4.36901e-15, -2.87988e-16, -6.20847e-18, 2.93855e-19),
}  # fmt: skip


def rows(d20, d29, d32, d53):
    """Surfaces 1 to 53: radius, thickness, (index, Abbe number)."""
    return [
        (497.51526, 2.5, (1.7725, 49.5)),  # 1
        (32.09747, 15.34143, None),
        (117.40597, 1.85, (1.7725, 49.5)),
        (60.03632, 11.922, None),
        (-102.03281, 1.75, (1.7725, 49.5)),  # 5
        (302.83186, 0.15, None),
        (87.76084, 6.56957, (1.80515, 25.5)),
        (566.61117, 2.57475, None),
        (3483.26414, 7.13203, (1.603112, 60.64)),
        (-80.68906, 7.2667, None),  # 10
        (707.1557, 8.8974, (1.43875, 94.99)),
        (-63.28583, 1.65, (1.654115, 39.7)),
        (-134.59681, 0.15, None),
        (116.12008, 1.65, (1.88221, 23.78)),
        (63.42628, 11.85375, (1.43875, 94.99)),  # 15
        (-313.22558, 0.18, None),
        (217.69179, 12.10741, (1.496999, 81.54)),
        (-71.3291, 0.18, None),
        (82.77703, 8.50249, (1.5924, 68.3)),
        (-349.58745, d20, None),  # 20
        (28.05654, 0.75, (1.882997, 40.76)),
        (13.50815, 3.69929, None),
        (177.13253, 0.75, (1.834, 37.16)),
        (27.96059, 3.88668, None),
        (-30.52153, 5.09071, (1.784723, 25.68)),  # 25
        (-10.4434, 0.8, (1.882997, 40.76)),
        (-66.74005, 0.13706, None),
        (45.66845, 2.43724, (1.592701, 35.31)),
        (-107.03858, d29, None),
        (-26.74621, 0.75, (1.740999, 52.64)),  # 30
        (51.58216, 2.26114, (1.808095, 22.76)),
        (-182.39114, d32, None),
        (INF, 1.4, None),  # 33: stop
        (542.88958, 3.08868, (1.72, 43.69)),
        (-60.67748, 0.15, None),  # 35
        (73.99391, 3.9077, (1.639999, 60.07)),
        (-96.76937, 0.22, None),
        (55.91255, 6.24462, (1.51633, 64.14)),
        (-41.37922, 1.0, (1.882997, 40.76)),
        (107.51631, 34.0, None),  # 40
        (71.70949, 5.19718, (1.567322, 42.8)),
        (-47.91739, 0.3, None),
        (-696.89119, 1.0, (1.882997, 40.76)),
        (21.68388, 6.16444, (1.51633, 64.14)),
        (-146.96232, 0.2, None),  # 45
        (34.21408, 7.74204, (1.51633, 64.14)),
        (-23.32121, 1.0, (1.882997, 40.76)),
        (82.17483, 0.87964, None),
        (45.55541, 6.21162, (1.51633, 64.14)),
        (-32.22841, 4.0, None),  # 50
        (INF, 33.0, (1.60859, 46.44)),
        (INF, 13.2, (1.5168, 64.17)),
        (INF, d53, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8223224B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
