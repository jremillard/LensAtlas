"""US8314996B2/embodiment-5: zoom lens, 11 elements, 5.13 to 63 mm, f/3.5 to 5.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d16, d18, d21
    1: (5.13, 3.5, 33.59, 0.85, 20.7, 2.5, 5.69, 5.21),
    2: (27.56, 4.63, 8.0, 19.5, 3.3, 1.5, 6.37, 14.5),
    3: (63.0, 5.97, 3.52, 26.21, 1.55, 0.5, 21.98, 7.36),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-0.0775765, -3.85283e-04, 5.7436e-06, -6.92005e-07, 8.51546e-08),
    14: (-9.64194, -2.31393e-05, 1.79539e-05, -9.53438e-07, 1.11464e-07),
}  # fmt: skip


def rows(d5, d11, d16, d18, d21):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (41.069, 1.1, (1.84666, 23.9)),  # 1
        (26.3, 2.85, (1.497, 81.5)),
        (121.593, 0.2, None),
        (26.171, 2.3, (1.6968, 55.5)),
        (94.129, d5, None),  # 5
        (110.635, 0.8, (1.83481, 42.7)),
        (6.355, 3.11, None),
        (-15.251, 0.65, (1.6968, 55.5)),
        (65.38, 0.95, None),
        (17.018, 1.3, (2, 16)),  # 10
        (53.947, d11, None),
        (INF, 1.1, None),  # 12: stop
        (6.428, 2.6, (1.55332, 71.7)),
        (-16.276, 1.44, None),
        (43.996, 0.7, (1.8061, 33.3)),  # 15
        (6.23, d16, None),
        (11.376, 2.2, (1.48749, 70.2)),
        (-380.889, d18, None),
        (19.187, 2.5, (1.65844, 50.9)),
        (-19.742, 0.8, (1.84666, 23.9)),  # 20
        (-109.516, d21, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 0.4, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8314996B2/embodiment-5")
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
    # From surface 21, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[20:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
