"""US8164674B2/example-1: zoom lens, 9 elements, 5.042 to 48.609 mm, f/2.91 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d3, d8, d14, d16, d20
    1: (5.04205, 2.9149, 40.35, 0.3, 13.56406, 2.15124, 3.41026, 0.38637),
    2: (15.62612, 5.05867, None, 7.89933, 6.42475, 12.52076, 1.38767, 0.41478),
    3: (48.6093, 6.0, None, 19.56758, 0.20022, 16.64146, 2.55974, 0.4293),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 7.1261e-06, -9.5994e-11, 2.8435e-10, -3.3886e-12, 0.0),
    4: (0.0, -2.2711e-04, 1.6054e-05, -7.9231e-07, 1.7115e-08, -1.463e-10),
    5: (0.0, 7.4976e-06, 1.9171e-05, -2.5872e-07, 1.4664e-09, -1.1648e-09),
    8: (0.0, -3.9092e-04, -4.5615e-06, -1.9641e-07, 1.1959e-08, 2.3141e-10),
    10: (0.0, -3.5333e-04, 2.1251e-05, 2.3517e-09, 7.4353e-07, -1.0754e-08),
    11: (0.0, 1.0797e-03, 6.3243e-05, -1.048e-07, 1.6437e-06, -4.0748e-08),
    15: (0.1753, 2.4585e-04, -4.0236e-06, -1.6021e-07, 0.0, 0.0),
    16: (-12.8225, 3.7539e-06, -1.4288e-05, 6.8251e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d8, d14, d16, d20):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (38.7462, 3.878, (1.7432, 49.34)),  # 1
        (-30.5842, 0.1001, (1.63387, 23.38)),
        (-167.1523, d3, None),
        (331.7471, 0.8, (1.85135, 40.1)),
        (6.561, 2.7714, None),  # 5
        (-98.0412, 1.3706, (1.94595, 17.98)),
        (-14.2755, 0.7, (1.7432, 49.34)),
        (118.5805, d8, None),
        (INF, 0.0, None),  # 9: stop
        (4.7451, 2.345, (1.59201, 67.02)),  # 10
        (-22.1177, 0.101, None),
        (6.4853, 1.6679, (1.497, 81.54)),
        (-6.8834, 0.572, (1.62004, 36.26)),
        (3.2387, d14, None),
        (21.9061, 2.945, (1.52542, 55.78)),  # 15
        (-13.2508, d16, None),
        (INF, 0.4, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8164674B2/example-1")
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
    # From surface 16, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[15:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
