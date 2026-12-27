"""US12724253B2/example-4: zoom lens, 12 elements, 3.65 to 28.98 mm, f/1.44 to 3.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d17, d21
    1: (3.65, 1.44, 55.62, 48.0, 1.09, 0.96),
    2: (14.34, 2.58, None, 9.9, 2.36, 13.87),
    3: (28.98, 3.3, None, 1.34, 10.54, 19.86),
}

ASPHERES = {  # surface: K, A4
    8: (-0.320404, -2.55905e-05),
    9: (2.83697, 4.40781e-05),
}  # fmt: skip


def rows(d6, d17, d21):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (71.188, 1.29, (1.497, 81.5)),  # 1
        (14.006, 8.0, None),
        (-35.563, 0.86, (1.7725, 49.6)),
        (16.513, 0.17, None),
        (17.223, 2.79, (1.95906, 17.5)),  # 5
        (39.26, d6, None),
        (INF, 0.09, None),  # 7: stop
        (12.544, 3.78, (1.59201, 67)),
        (-98.106, 0.17, None),
        (14.787, 3.12, (1.713, 53.9)),  # 10
        (-345.49, 0.6, (1.72825, 28.5)),
        (9.231, 4.68, None),
        (-17.632, 0.72, (1.6968, 55.5)),
        (-16.355, 0.17, None),
        (15.66, 0.6, (1.89286, 20.4)),  # 15
        (13.461, 3.97, (1.59522, 67.7)),
        (-36.323, d17, None),
        (-39.722, 1.17, (1.95906, 17.5)),
        (-16.902, 1.13, None),
        (-12.305, 0.6, (1.7888, 28.4)),  # 20
        (-533.81, d21, None),
        (11.894, 0.92, (1.883, 40.8)),
        (17.308, 2.6, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 1.0, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12724253B2/example-4")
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
