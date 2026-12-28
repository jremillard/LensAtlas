"""US8837055B2/embodiment-6: zoom lens, 16 elements, 46.35 to 169.75 mm, f/4.12 to 5.77. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d5, d8, d10, d19, d26, d28
    1: (46.3504, 4.12045, 13.3944, 1.0, 5.3255, 29.2862, 8.2271, 8.3374, 16.957905),
    2: (88.6905, 5.25336, 6.8398, 16.9489, 5.0984, 13.5643, 9.5065, 7.058, 16.957044),
    3: (169.75, 5.76849, 3.634, 31.2394, 3.3722, 1.0, 3.1, 13.4646, 16.954983),
}

ASPHERES = {  # surface: K, A4, A6
    11: (0.0, -1.02115e-05, -1.05302e-08),
    12: (0.0, 3.20166e-06, 1.24871e-08),
    17: (0.0, -2.23016e-05, 2.24085e-09),
}  # fmt: skip


def rows(d5, d8, d10, d19, d26, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (66.9538, 1.0, (1.80518, 25.5)),  # 1
        (42.5747, 4.9931, (1.497, 81.6)),
        (-396.4551, 0.15, None),
        (57.1057, 3.3683, (1.48749, 70.4)),
        (-1612.5577, d5, None),  # 5
        (674.999, 0.9, (1.8061, 33.3)),
        (15.5678, 2.1945, (1.94595, 18)),
        (29.6247, d8, None),
        (-33.3082, 0.7, (1.62041, 60.3)),
        (257.3856, d10, None),  # 10
        (18.9262, 4.0769, (1.7143, 38.9)),
        (-303.0649, 1.5, None),
        (INF, 1.5701, None),  # 13: stop
        (101.7772, 0.8, (1.90366, 31.3)),
        (13.425, 3.857, (1.497, 81.6)),  # 15
        (200.2069, 6.4327, None),
        (23.0012, 3.8789, (1.5067, 70.5)),
        (-25.704, 0.8, (1.80518, 25.5)),
        (-33.8308, d19, None),
        (21.2256, 0.6, (1.83481, 42.7)),  # 20
        (12.9142, 3.8795, None),
        (-38.3393, 0.6, (1.7725, 49.6)),
        (18.917, 3.0076, (1.76182, 26.6)),
        (-51.1154, 0.15, None),
        (48.9473, 0.8154, (1.7725, 49.6)),  # 25
        (18.6416, d26, None),
        (17.4728, 3.1594, (1.5168, 64.2)),
        (29.439, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8837055B2/embodiment-6")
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
