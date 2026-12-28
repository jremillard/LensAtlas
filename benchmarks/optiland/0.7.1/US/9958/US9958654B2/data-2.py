"""US9958654B2/data-2: zoom lens, 10 elements, 3.29 to 15.96 mm, f/1.79 to 1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d16, d19
    1: (3.29, 1.79, 25.58, 0.63, 7.87, 2.88, 2.76),
    2: (8.13, 1.85, 10.97, 5.21, 3.29, 1.95, 3.69),
    3: (15.96, 1.85, 5.64, 7.79, 0.71, 2.43, 3.22),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -1.05005e-03, -7.31739e-05, 9.07374e-06, -7.62482e-07),
    14: (0.0, 8.7454e-04, -2.6977e-05, 0.0, 0.0),
    17: (0.0, -6.97273e-04, 7.97059e-05, -2.48511e-05, 1.76575e-06),
}  # fmt: skip


def rows(d5, d11, d16, d19):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (77.734, 0.7, (1.95906, 17.5)),  # 1
        (20.253, 2.25, (1.7725, 49.6)),
        (-44.522, 0.15, None),
        (10.096, 1.5, (1.91082, 35.3)),
        (17.216, d5, None),  # 5
        (23.597, 0.45, (1.83481, 42.7)),
        (4.505, 1.95, None),
        (-6.366, 0.45, (1.6968, 55.5)),
        (10.182, 0.73, None),
        (12.705, 0.81, (1.95906, 17.5)),  # 10
        (-455.829, d11, None),
        (INF, 0.0, None),  # 12: stop
        (4.559, 1.94, (1.76802, 49.2)),
        (-21.988, 0.15, None),
        (10.784, 0.45, (1.80809, 22.8)),  # 15
        (4.101, d16, None),
        (8.435, 1.83, (1.76802, 49.2)),
        (-5.764, 0.45, (1.95906, 17.5)),
        (-13.177, d19, None),
        (INF, 0.8, (1.51, 60)),  # 20
        (INF, 1.1, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9958654B2/data-2")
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
    # From surface 19, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[18:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
