"""US8379114B2/embodiment-1: zoom lens, 13 elements, 4.647 to 43.654 mm, f/3.22 to 6.13. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d6, d12, d19, d21, d23, d25
    1: (4.6466, 3.21632, 42.0235, 0.3, 16.0289, 1.5129, 2.4853, 4.7679, 0.779364),
    2: (14.2428, 4.83255, None, 7.6536, 5.67, 7.4323, 3.9951, 4.5287, 0.751535),
    3: (43.6536, 6.12759, None, 17.95, 0.5031, 11.3336, 5.9037, 2.6676, 0.738896),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    7: (0.0, -8.94401e-04, 6.21567e-05, -1.98151e-06, 2.99161e-08, -1.77821e-10, 0.0),
    8: (0.0, -1.0603e-03, 2.36965e-05, 1.64213e-06, -5.56501e-08, -1.14121e-09, 0.0),
    9: (0.0, 5.29698e-05, -3.6882e-06, 3.32156e-07, -6.16745e-09, 0.0, 0.0),
    14: (0.0, -7.42045e-04, -9.81495e-06, -1.14627e-05, 2.41648e-06, -2.74102e-07, 1.22994e-08),
    15: (0.0, 6.07823e-04, -6.47865e-05, 4.56339e-06, -2.28093e-07, -1.28148e-08, 3.13084e-09),
    19: (0.0, 1.9016e-04, 8.06372e-05, 5.0236e-06, -1.29991e-06, 0.0, 0.0),
    20: (0.0, -3.85673e-04, 1.93928e-05, -8.2395e-07, 4.98393e-09, 0.0, 0.0),
    22: (0.0, 1.33733e-03, -8.4085e-05, 5.2102e-06, -1.89946e-07, 2.92945e-09, 0.0),
    23: (0.0, 1.25012e-03, -9.34022e-05, 5.55813e-06, -2.00544e-07, 3.06426e-09, 0.0),
}  # fmt: skip


def rows(d6, d12, d19, d21, d23, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (34.3493, 0.65, (1.84666, 23.8)),  # 1
        (21.4775, 0.01, (1.56732, 42.8)),
        (21.4775, 2.038, (1.497, 81.6)),
        (147.0718, 0.15, None),
        (26.4904, 1.6186, (1.7725, 49.6)),  # 5
        (130.7019, d6, None),
        (57.01, 0.3, (1.84973, 40.6)),
        (5.4504, 3.0783, None),
        (-17.3738, 0.4, (1.772, 50)),
        (41.7644, 0.1501, None),  # 10
        (15.4889, 1.198, (1.94595, 18)),
        (-395.3034, d12, None),
        (INF, 0.4, None),  # 13: stop
        (5.0726, 1.8732, (1.51776, 69.9)),
        (-14.5216, 0.2909, None),  # 15
        (7.309, 1.1464, (1.6968, 55.5)),
        (-66.8249, 0.01, (1.56732, 42.8)),
        (-66.8249, 0.3, (1.684, 31.3)),
        (3.8759, d19, None),
        (12.6381, 0.5, (1.684, 31.3)),  # 20
        (8.9393, d21, None),
        (26.9666, 1.6864, (1.58332, 59.1)),
        (-17.1298, d23, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8379114B2/embodiment-1")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
