"""US7616386B2/example-4: zoom lens, 11 elements, 4.85 to 59.998 mm, f/1.85 to 3.01. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d21
    1: (4.8502, 1.85, 28.56, 0.7, 16.58036, 4.44365, 6.6345),
    2: (21.6739, 2.7, 6.94, 12.44849, 4.83187, 2.4392, 8.63895),
    3: (59.9984, 3.01, 2.52, 16.57634, 0.70402, 9.28589, 1.79226),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (-0.23911, -6.38329e-05, -2.20313e-06, 3.9629e-08),
    17: (1.08967, -1.77316e-04, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d18, d21):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (35.34824, 1.15, (2.095, 29.4)),  # 1
        (18.89327, 4.6, (1.5924, 68.3)),
        (-462.3355, 0.17, None),
        (18.19543, 3.25, (1.696797, 55.5)),
        (100.74837, d5, None),  # 5
        (57.14802, 0.7, (1.882997, 40.8)),
        (5.44873, 2.3, None),
        (-21.33697, 0.6, (1.58913, 61.1)),
        (12.29605, 0.68, None),
        (9.96332, 1.3, (1.92286, 18.9)),  # 10
        (25.22782, d11, None),
        (8.2164, 2.2, (1.6935, 53.2)),
        (39.96669, 1.3, None),
        (INF, 2.2, None),  # 14: stop
        (17.98871, 0.6, (1.808095, 22.8)),  # 15
        (7.32207, 0.3, None),
        (16.39284, 1.7, (1.583126, 59.4)),
        (-125.78137, d18, None),
        (10.7356, 2.75, (1.772499, 49.6)),
        (-11.53581, 0.6, (1.84666, 23.9)),  # 20
        (-61.29131, d21, None),
        (INF, 2.0, (1.51633, 64.1)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7616386B2/example-4")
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
