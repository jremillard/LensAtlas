"""US12411324B2/example-4: zoom lens, 16 elements, 10.5 to 19.69 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d10, d11, d17, d27
    1: (10.5, 4.12, 61.7, 19.92, 1.3, 3.29, 8.15),
    2: (14.59, 4.12, 55.21, 9.22, 1.74, 2.85, 15.99),
    3: (19.69, 4.12, 47.7, 2.25, 1.92, 2.67, 25.72),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 2.73444e-06, -2.04458e-10, -1.1071e-12, 8.13351e-16, 0.0),
    2: (-1.08469, 5.05865e-06, -4.69295e-09, 1.90605e-13, -1.15249e-13, 1.09903e-16),
    5: (1.07137, 5.9554e-05, -1.59697e-07, 1.46894e-10, 0.0, 0.0),
    6: (3.15076, 6.00822e-05, -1.25125e-07, -9.05637e-10, 3.54713e-12, 0.0),
    27: (0.0, 3.81421e-05, 6.96414e-08, -6.50446e-10, 8.82367e-14, 0.0),
}  # fmt: skip


def rows(d10, d11, d17, d27):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (56.725, 3.5, (1.58313, 59.4)),  # 1
        (16.247, 8.0, None),
        (47.182, 2.3, (1.8515, 40.8)),
        (16.606, 13.49, None),
        (-27.537, 2.3, (1.43875, 94.7)),  # 5
        (48.093, 1.58, None),
        (31.644, 5.3, (1.738, 32.3)),
        (-46.0, 0.4, None),
        (-38.0, 1.2, (1.804, 46.5)),
        (-176.688, d10, None),  # 10
        (INF, d11, None),  # 11: stop
        (20.075, 1.0, (1.92286, 18.9)),
        (11.75, 4.8, (1.66672, 48.3)),
        (-366.339, 0.52, None),
        (-54.856, 1.0, (1.8707, 40.7)),  # 15
        (12.212, 4.92, (1.84666, 23.9)),
        (-93.053, d17, None),
        (16.685, 1.2, (1.91082, 35.3)),
        (12.147, 7.91, (1.497, 81.5)),
        (-19.012, 0.2, None),  # 20
        (-28.442, 1.1, (1.90043, 37.4)),
        (174.067, 0.2, None),
        (18.819, 1.5, (1.95375, 32.3)),
        (11.822, 9.62, (1.497, 81.5)),
        (-29.854, 1.0, None),  # 25
        (-20.39, 1.5, (1.854, 40.4)),
        (-55.0, d27, None),
        (277.215, 3.5, (1.84666, 23.9)),
        (-157.1, 13.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12411324B2/example-4")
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
