"""US9459433B2/example-5: zoom lens, 16 elements, 40.8 to 147 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d19, d22, d24
    1: (40.8, 2.88, 15.44, 2.4943, 52.44395, 2.50417, 17.07154, 2.73663),
    2: (77.27, 2.88, None, 30.59582, 25.5283, 4.76227, 13.51727, 2.84689),
    3: (147.0, 2.88, None, 51.19639, 2.0, 4.18222, 17.35716, 2.51489),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -1.4143e-06, 7.9218e-09, 3.1335e-11, 1.1407e-13),
    14: (0.0, 1.2359e-05, 9.5589e-09, 2.5501e-11, 1.6154e-13),
    22: (-0.1354, -8.5033e-07, 1.0132e-09, 6.926e-12, -3.4094e-13),
    25: (-0.738, 2.2116e-06, -2.0812e-09, 4.2918e-12, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d22, d24):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (134.9486, 2.6, (1.7847, 26.29)),  # 1
        (85.7108, 7.71, (1.497, 81.61)),
        (-378.5479, 0.15, None),
        (97.2254, 5.57, (1.43875, 94.93)),
        (1550.7095, d5, None),  # 5
        (-193.9455, 3.34, (1.8081, 22.76)),
        (-56.1806, 1.6, (1.48749, 70.23)),
        (30.9727, 2.72, (1.8, 29.84)),
        (39.6063, 4.62, None),
        (-49.0198, 1.5, (1.83481, 42.73)),  # 10
        (412.1838, d11, None),
        (INF, 1.5, None),  # 12: stop
        (36.8396, 5.93, (1.497, 81.61)),
        (-99.6733, 7.26, None),
        (71.6875, 1.5, (1.84666, 23.78)),  # 15
        (32.9642, 6.89, (1.59282, 68.63)),
        (-48.6098, 0.15, None),
        (160.2791, 3.34, (1.497, 81.61)),
        (-108.2042, d19, None),
        (612.6728, 2.0, (1.92286, 18.9)),  # 20
        (-91.2779, 1.0, (1.7432, 49.29)),
        (22.2784, d22, None),
        (-767.1005, 1.0, (1.62004, 36.26)),
        (27.5755, d24, None),
        (31.2366, 7.69, (1.8061, 40.88)),  # 25
        (-26.4752, 1.3, (1.64769, 33.79)),
        (INF, 26.8405, None),
        (INF, 4.0, (1.51633, 64.14)),
        (INF, 0.8, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9459433B2/example-5")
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
    # From surface 26, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[25:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
