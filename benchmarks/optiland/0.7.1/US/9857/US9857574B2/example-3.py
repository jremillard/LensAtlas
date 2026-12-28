"""US9857574B2/example-3: zoom lens, 13 elements, 9.501 to 87.808 mm, f/2.9 to 6.17. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d10, d19, d21, d23, d25
    1: (9.5013, 2.89957, 41.9975, 0.5, 21.1442, 2.1062, 4.921, 10.4047, 1.342995),
    2: (28.6531, 4.7184, 15.8108, 8.1372, 6.6667, 9.758, 13.8176, 8.8801, 1.354545),
    3: (87.8077, 6.17431, 5.2783, 27.1585, 1.0, 13.686, 20.7059, 2.5335, 1.248634),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, 1.51523e-06, 1.50964e-09, -1.29873e-11, 2.76658e-14, 0.0),
    5: (0.0, -3.53666e-05, 5.68006e-07, -3.57814e-09, 6.28382e-12, 0.0),
    6: (-0.458008, 2.00404e-05, 6.98882e-07, 1.94959e-09, 1.79084e-10, 0.0),
    12: (0.0, -3.50717e-05, -1.12679e-07, 6.64006e-08, -3.33344e-09, 6.00482e-11),
    13: (0.0, 7.23263e-05, -3.43532e-08, 7.8407e-08, -4.12426e-09, 7.74508e-11),
    20: (0.0, 1.0394e-04, -2.26979e-06, -1.27963e-08, -6.72859e-10, 0.0),
    21: (0.0, 1.63004e-04, -2.36966e-06, -4.56247e-08, -8.92935e-11, 0.0),
    22: (0.0, -8.29394e-06, 3.07234e-07, 4.54318e-09, -4.30909e-11, 0.0),
    23: (0.0, -2.81224e-06, -1.43064e-07, 1.20518e-08, -7.72138e-11, 0.0),
}  # fmt: skip


def rows(d4, d10, d19, d21, d23, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (30.3847, 0.75, (1.92286, 20.9)),  # 1
        (23.2591, 0.01, (1.56732, 42.8)),
        (23.2591, 4.4032, (1.58575, 59.5)),
        (-440.0156, d4, None),
        (500.0, 0.7, (1.80755, 40.9)),  # 5
        (9.3872, 4.5144, None),
        (-19.4826, 0.5, (1.72916, 54.7)),
        (83.8434, 0.15, None),
        (25.8165, 1.3844, (1.94595, 18)),
        (-662.5136, d10, None),  # 10
        (INF, 1.0, None),  # 11: stop
        (10.5203, 2.2421, (1.80755, 40.9)),
        (214.3746, 0.2001, None),
        (10.291, 1.8182, (1.497, 81.6)),
        (41.0739, 0.01, (1.56732, 42.8)),  # 15
        (41.0739, 0.5, (1.80518, 25.5)),
        (7.2598, 1.5097, None),
        (27.9267, 1.6611, (1.48749, 70.4)),
        (-19.8568, d19, None),
        (91.2528, 0.55, (1.80755, 40.9)),  # 20
        (18.9776, d21, None),
        (184.4864, 3.3893, (1.5338, 55.6)),
        (-19.4571, d23, None),
        (INF, 0.9, (1.5168, 64.2)),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9857574B2/example-3")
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
