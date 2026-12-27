"""US10502937B2/example-4: zoom lens, 14 elements, 3.879 to 54.9 mm, f/1.63 to 3.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d19, d21, d28
    1: (3.879, 1.629, 45.9, 0.6, 41.479, 14.64, 1.9, 9.993, 3.50972),
    2: (14.587, 2.899, None, 23.23, 18.849, 2.035, 8.491, 16.007, 3.51043),
    3: (54.9, 3.904, None, 40.809, 1.27, 1.2, 19.033, 6.3, 3.508809),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 1.6593e-04, -2.501e-06, 1.2225e-08),
    9: (0.0, 4.956e-05, -2.6403e-06, 1.4805e-08),
    13: (0.0, -7.5125e-06, 5.6081e-10, -2.6193e-10),
    14: (0.0, 1.4926e-05, -4.4055e-08, 0.0),
    20: (0.0, -6.3082e-05, 1.0321e-06, 0.0),
    21: (0.0, -1.0288e-04, 5.8458e-07, 0.0),
    22: (0.0, 1.7962e-05, -1.7638e-07, -3.2203e-09),
    23: (0.0, 1.0249e-04, -3.9344e-07, -2.9394e-09),
}  # fmt: skip


def rows(d5, d11, d12, d19, d21, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (76.71, 1.6, (2.001, 29.13)),  # 1
        (37.117, 7.55, (1.6968, 55.53)),
        (201.575, 0.25, None),
        (40.159, 4.858, (1.72916, 54.68)),
        (132.825, d5, None),  # 5
        (148.223, 0.95, (1.7725, 49.6)),
        (9.956, 6.392, None),
        (-25.165, 0.8, (1.8061, 40.92)),
        (18.527, 4.337, None),
        (64.054, 3.4, (1.92119, 23.96)),  # 10
        (-46.576, d11, None),
        (INF, d12, None),  # 12: stop
        (24.473, 4.017, (1.8061, 40.92)),
        (-62.292, 3.643, None),
        (24.045, 3.2, (1.497, 81.54)),  # 15
        (-556.986, 1.0, (1.92119, 23.96)),
        (15.005, 1.095, None),
        (22.945, 3.9, (1.59282, 68.63)),
        (-27.96, d19, None),
        (-25.861, 0.5, (1.61881, 63.85)),  # 20
        (18.383, d21, None),
        (18.201, 4.6, (1.61881, 63.85)),
        (-32.61, 2.568, None),
        (16.399, 1.0, (2.00069, 25.46)),
        (8.7, 5.0, (1.618, 63.4)),  # 25
        (-43.134, 1.128, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10502937B2/example-4")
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
