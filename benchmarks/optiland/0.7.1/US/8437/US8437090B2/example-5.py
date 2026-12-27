"""US8437090B2/example-5: zoom lens, 12 elements, 5.01 to 68.25 mm, f/3.08 to 6.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d20, d23
    1: (5.01, 3.08, 38.19, 0.69, 14.63, 1.9, 1.6, 6.7),
    2: (16.66, 4.34, None, 11.39, 3.75, 2.45, 3.07, 13.85),
    3: (68.25, 6.08, None, 26.74, 0.69, 3.59, 21.07, 7.44),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-1.08028, 7.05087e-04, 2.09739e-05, -7.34249e-07, 2.84558e-08),
    12: (-1.42301, 8.27856e-05, 1.64853e-05, 2.43605e-06, -2.21873e-07),
    13: (-165.69, 1.77865e-05, 2.70905e-05, 1.92902e-06, -2.07273e-07),
}  # fmt: skip


def rows(d5, d11, d18, d20, d23):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (46.956, 0.9, (1.84666, 23.9)),  # 1
        (28.657, 2.4, (1.497, 81.5)),
        (383.163, 0.2, None),
        (28.893, 1.95, (1.6968, 55.5)),
        (126.728, d5, None),  # 5
        (-112.475, 0.95, (1.85135, 40.1)),
        (5.364, 2.13, None),
        (-34.451, 0.6, (1.804, 46.6)),
        (19.993, 0.2, None),
        (10.523, 1.3, (1.92286, 18.9)),  # 10
        (59.521, d11, None),
        (7.637, 1.4, (1.58313, 59.4)),
        (-48.324, 0.92, None),
        (INF, 1.48, None),  # 14: stop
        (13.71, 0.6, (1.94595, 18)),  # 15
        (7.544, 0.48, None),
        (60.712, 1.45, (1.60311, 60.6)),
        (-9.339, d18, None),
        (-15.865, 0.5, (1.48749, 70.2)),
        (45.081, d20, None),  # 20
        (17.556, 2.2, (1.6968, 55.5)),
        (-32.092, 0.6, (1.92286, 18.9)),
        (-67.453, d23, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 0.4, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8437090B2/example-5")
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
