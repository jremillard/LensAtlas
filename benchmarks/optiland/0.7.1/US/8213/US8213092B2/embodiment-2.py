"""US8213092B2/embodiment-2: zoom lens, 8 elements, 4.63 to 34.8 mm, f/2.28 to 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d13, d16, d18
    1: (4.63, 2.28, 35.48, 29.74, 2.29, 3.05, 2.01),
    2: (17.81, 4.07, 12.27, 3.84, 6.66, 9.33, 6.27),
    3: (34.8, 7.0, 6.35, 1.1, 10.68, 22.6, 3.91),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (54.307, 2.85728e-05, -7.75299e-07, 1.27376e-08, -5.7523e-11),
    2: (-1.4024, 3.28733e-04, -2.18746e-06, 3.99269e-08, -5.53763e-11),
    6: (0.0647004, -6.81213e-05, -6.5924e-08, -4.99637e-08, -1.12981e-09),
    7: (-1616.48, -2.27104e-05, -1.12663e-06, -4.72041e-09, -3.26813e-09),
}  # fmt: skip


def rows(d4, d13, d16, d18):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (-118.886, 1.0, (1.80604, 40.8)),  # 1
        (7.076, 2.8, None),
        (12.685, 1.8, (1.92286, 18.9)),
        (24.113, d4, None),
        (INF, -0.6, None),  # 5: stop
        (9.879, 2.5, (1.84862, 40)),
        (198.174, 0.38, None),
        (8.427, 2.4, (1.71999, 50.2)),
        (-12.929, 0.9, (2.0033, 28.3)),
        (6.021, 1.3, None),  # 10
        (19.416, 1.4, (1.7725, 49.6)),
        (-17.011, 0.0, None),
        (INF, d13, None),
        (-21.922, 0.65, (1.883, 40.8)),
        (124.435, 0.2, None),  # 15
        (INF, d16, None),
        (15.316, 2.0, (1.7725, 49.6)),
        (-135.554, d18, None),
        (INF, 1.3, (1.51633, 64.1)),
        (INF, 0.64, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8213092B2/embodiment-2")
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
