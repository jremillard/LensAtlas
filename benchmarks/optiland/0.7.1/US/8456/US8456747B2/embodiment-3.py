"""US8456747B2/embodiment-3: zoom lens, 23 elements, 8 to 136 mm, f/1.9 to 2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 24

POSITIONS = {  # focal length, F-number, half field, d11, d16, d20, d23
    1: (8.0, 1.9, 34.51, 1.5, 0.15, 43.08, 5.55),
    2: (16.24, 1.9, 18.71, 19.61, 1.0, 21.37, 8.31),
    3: (32.98, 1.9, 9.47, 31.74, 0.13, 8.36, 10.05),
    4: (56.07, 1.9, 5.6, 38.03, 0.16, 2.71, 9.39),
    5: (136.0, 2.5, 2.32, 44.43, 0.15, 4.34, 1.35),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (213.81, 1.16046e-05, -1.85889e-08, -3.00851e-11, -4.90371e-14),
}  # fmt: skip


def rows(d11, d16, d20, d23):
    """Surfaces 1 to 44: radius, thickness, (index, Abbe number)."""
    return [
        (-200.841, 2.2, (1.801, 35)),  # 1
        (118.901, 7.85, None),
        (188.249, 2.2, (1.84666, 23.8)),
        (90.08, 11.71, (1.43875, 95)),
        (-211.855, 0.5, None),  # 5
        (142.502, 10.56, (1.43387, 95.1)),
        (-128.054, 5.05, None),
        (98.522, 8.55, (1.72916, 54.7)),
        (-434.439, 0.15, None),
        (58.974, 5.03, (1.788, 47.4)),  # 10
        (103.504, d11, None),
        (235.195, 1.0, (1.83481, 42.7)),
        (14.331, 6.59, None),
        (-378.78, 7.17, (1.80809, 22.8)),
        (-13.499, 0.75, (1.816, 46.6)),  # 15
        (73.458, d16, None),
        (23.684, 3.48, (1.51742, 52.4)),
        (-109.817, 1.0, None),
        (-29.663, 0.75, (1.834, 37.2)),
        (-354.593, d20, None),  # 20
        (-24.442, 0.75, (1.755, 52.3)),
        (46.123, 2.66, (1.84666, 23.8)),
        (-357.005, d23, None),
        (INF, 1.34, None),  # 24: stop
        (846.116, 4.51, (1.67003, 47.2)),  # 25
        (-32.916, 0.2, None),
        (51.557, 3.71, (1.48749, 70.2)),
        (-664.151, 0.15, None),
        (90.425, 5.79, (1.50127, 56.5)),
        (-32.267, 1.2, (1.883, 40.8)),  # 30
        (-471.83, 33.0, None),
        (64.432, 5.22, (1.497, 81.5)),
        (-43.149, 0.5, None),
        (-138.707, 1.4, (1.834, 37.2)),
        (27.24, 5.2, (1.48749, 70.2)),  # 35
        (-366.027, 2.12, None),
        (50.056, 7.49, (1.50127, 56.5)),
        (-25.415, 1.4, (1.883, 40.8)),
        (-120.075, 1.32, None),
        (48.467, 4.97, (1.51742, 52.4)),  # 40
        (-69.886, 4.0, None),
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.51633, 64.2)),
        (INF, 8.49, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8456747B2/embodiment-3")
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
