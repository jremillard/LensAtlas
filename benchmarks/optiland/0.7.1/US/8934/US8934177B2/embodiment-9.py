"""US8934177B2/embodiment-9: zoom lens, 13 elements, 15.45 to 72.75 mm, f/3.61 to 5.77. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d4, d10, d19, d21, d23
    1: (15.4499, 3.60557, 38.096, 1.0, 29.2061, 3.1, 8.0213, 14.948934),
    2: (33.5264, 5.151, None, 8.9724, 13.8201, 5.2181, 13.3165, 14.948606),
    3: (72.7498, 5.76827, None, 17.814, 2.0851, 8.2611, 13.167, 14.947533),
}

ASPHERES = {  # surface: K, A4, A6
    4: (0.0, 1.6958e-06, 0.0),
    16: (0.0, 1.42517e-04, 0.0),
    17: (0.0, -1.94715e-05, -1.68147e-07),
    23: (0.0, -1.97231e-05, -1.00963e-07),
}  # fmt: skip


def rows(d4, d10, d19, d21, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (33.1076, 1.3, (1.84666, 23.8)),  # 1
        (21.7145, 7.4202, (1.72916, 54.7)),
        (540.134, 0.1, (1.5134, 52.9)),
        (779.2331, d4, None),
        (382.5264, 1.15, (1.91082, 35.2)),  # 5
        (11.9836, 5.0922, None),
        (-31.6073, 0.85, (1.6968, 55.5)),
        (48.0116, 0.15, None),
        (24.8393, 2.2618, (1.94595, 18)),
        (127.011, d10, None),  # 10
        (INF, 1.5, None),  # 11: stop
        (10.787, 2.3122, (1.71736, 29.5)),
        (16.0009, 0.15, None),
        (12.2079, 0.5, (1.90366, 31.3)),
        (7.1851, 4.6366, (1.5067, 70.5)),  # 15
        (165.5585, 2.1834, None),
        (34.0233, 3.0645, (1.587, 59.6)),
        (-11.4129, 0.5, (1.8061, 33.3)),
        (-19.5012, d19, None),
        (489.147, 0.6, (1.8045, 39.6)),  # 20
        (11.8643, d21, None),
        (56.9779, 3.9516, (1.5067, 70.5)),
        (-43.4499, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8934177B2/embodiment-9")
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
