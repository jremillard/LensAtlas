"""US9964743B2/embodiment-3: zoom lens, 14 elements, 3.6 to 9.28 mm, f/1.8 to 2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d23, d26
    1: (3.6, 1.8, 39.8, 0.6, 48.76, 12.13, 4.03),
    2: (40.18, 3.5, 4.27, 31.79, 10.04, 5.22, 18.47),
    3: (180.0, 5.6, 0.95, 39.59, 1.77, 22.13, 2.03),
    4: (9.28, 2.5, 17.92, 14.25, 27.13, 15.89, 8.26),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (-0.267885, 3.1381e-06, -1.61502e-07, -1.78081e-09),
    17: (-1.97044, 4.3715e-05, -3.95984e-07, 0.0),
    24: (-2.24477, 3.33214e-05, -4.39373e-08, 0.0),
}  # fmt: skip


def rows(d7, d14, d23, d26):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (70.615, 1.25, (1.85478, 24.8)),  # 1
        (43.505, 6.69, (1.497, 81.5)),
        (350.006, 0.15, None),
        (47.844, 3.39, (1.59522, 67.7)),
        (126.104, 0.1, None),  # 5
        (40.721, 3.08, (1.59522, 67.7)),
        (95.108, d7, None),
        (45.836, 0.45, (2.001, 29.1)),
        (7.2, 4.97, None),
        (-32.239, 0.4, (1.91082, 35.3)),  # 10
        (24.28, 0.12, None),
        (14.516, 3.66, (1.95906, 17.5)),
        (-21.812, 0.4, (2.001, 29.1)),
        (60.799, d14, None),
        (INF, 0.34, None),  # 15: stop
        (12.896, 3.5, (1.58313, 59.4)),
        (62.566, 0.1, None),
        (19.668, 1.68, (1.72916, 54.7)),
        (46.477, 1.0, None),
        (17.142, 0.55, (1.84666, 23.8)),  # 20
        (9.45, 2.84, None),
        (20.277, 2.0, (1.48749, 70.2)),
        (195.097, d23, None),
        (18.649, 2.2, (1.55332, 71.7)),
        (-23.644, 0.5, (1.85478, 24.8)),  # 25
        (-53.634, d26, None),
        (INF, 1.44, (1.515, 70)),
        (INF, 3.8, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9964743B2/embodiment-3")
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
    # From surface 26, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[25:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
