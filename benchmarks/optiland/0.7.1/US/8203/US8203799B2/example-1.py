"""US8203799B2/example-1: zoom lens, 6 elements, 6.308 to 17.688 mm, f/3.07 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d4, d9, d11
    1: (6.30809, 3.0661, 33.9, 8.7843, 2.8732, 2.1592),
    2: (9.87135, 4.0008, 20.7, 4.19463, 5.89577, 1.9891),
    3: (17.68758, 5.797, 12.0, 0.3, 11.90696, 2.00744),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-1.0, -1.8269e-03, 6.1109e-05, -9.3256e-07),
    4: (-1.349, -2.1941e-03, 9.945e-05, -2.0299e-06),
    5: (-2.0914, 5.599e-03, -9.2419e-05, 1.9178e-04),
    6: (-1.0, 6.3593e-03, -4.5597e-04, 3.7058e-04),
    8: (0.0, -2.3424e-03, 0.0, 0.0),
    9: (-0.9339, -1.5504e-03, 1.0578e-03, -2.0001e-04),
    11: (-5.265, -7.0517e-04, 7.4408e-06, 0.0),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (75.5728, 0.658, (1.53071, 55.69)),  # 1
        (11.1442, 0.35, (1.63494, 23.22)),
        (17.0, 0.5626, (1.53071, 55.69)),
        (7.3557, d4, None),
        (4.1406, 1.2, (1.85135, 40.1)),  # 5
        (-52.5261, 0.1, None),
        (INF, 0.2, None),  # 7: stop
        (5.4685, 1.2, (2.10223, 16.77)),
        (2.4859, d9, None),
        (7677.9947, 2.1, (1.7432, 49.34)),  # 10
        (-7.2342, d11, None),
        (INF, 0.3, (1.54771, 62.84)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.40032, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8203799B2/example-1")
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
