"""US10133042B2/data-5: zoom lens, 14 elements, 3.36 to 168 mm, f/1.8 to 5.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d19, d22
    1: (3.36, 1.8, 38.79, 0.8, 41.03, 4.83, 0.7),
    2: (45.82, 3.2, 3.75, 29.53, 8.09, 2.67, 7.06),
    3: (168.0, 5.4, 1.02, 35.92, 1.0, 9.73, 0.7),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (-0.146424, 0.0, -7.57898e-07, 2.90676e-08),
    16: (-0.940436, 3.75799e-05, -3.80078e-07, 1.13048e-08),
    17: (-248.207, -3.0865e-05, 9.95002e-07, 0.0),
    20: (2.35209, -1.94932e-04, -4.64176e-06, 0.0),
}  # fmt: skip


def rows(d7, d14, d19, d22):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (64.636, 1.25, (2.00069, 25.5)),  # 1
        (40.259, 5.01, (1.497, 81.5)),
        (391.301, 0.1, None),
        (42.66, 3.39, (1.59522, 67.7)),
        (240.889, 0.1, None),  # 5
        (37.683, 2.36, (1.59522, 67.7)),
        (73.692, d7, None),
        (209.196, 0.4, (1.88202, 37.2)),
        (6.229, 3.98, None),
        (-20.73, 0.4, (2.001, 29.1)),  # 10
        (56.873, 0.2, None),
        (15.713, 2.36, (1.95906, 17.5)),
        (-16.763, 0.4, (2.001, 29.1)),
        (58.806, d14, None),
        (INF, 0.5, None),  # 15: stop
        (10.537, 4.49, (1.6935, 53.2)),
        (-62.242, 0.2, None),
        (11.382, 0.8, (2.001, 29.1)),
        (7.816, d19, None),
        (12.419, 2.74, (1.55332, 71.7)),  # 20
        (-11.222, 0.5, (1.92286, 18.9)),
        (-18.307, d22, None),
        (133.906, 0.5, (1.883, 40.8)),
        (9.17, 0.97, None),
        (INF, 8.0, (1.90366, 31.3)),  # 25
        (INF, 3.3, None),
        (11.299, 1.69, (1.54814, 45.8)),
        (-29.479, 4.3, None),
        (INF, 1.44, (1.51633, 64.1)),
        (INF, 0.5, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10133042B2/data-5")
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
    # From surface 28, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[27:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
