"""US8049969B2/example-3: zoom lens, 9 elements, 4.52 to 23.6 mm, f/2.9 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d14, d16, d18
    1: (4.52, 2.9, 45.85, 24.51, 1.45, 2.1, 1.73),
    2: (11.53, 4.28, None, 6.73, 2.71, 6.97, 4.08),
    3: (23.6, 6.0, None, 1.83, 10.02, 13.76, 3.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 5.49792e-04, -6e-06, 1.95148e-08, 0.0),
    2: (0.0, 4.83437e-05, 1.20289e-05, 6.18006e-08, -7.30695e-09),
    3: (0.0, -5.0042e-04, 4.82138e-06, -1.97022e-08, 0.0),
    4: (0.0, -4.09429e-04, 2.54425e-06, 0.0, 0.0),
    6: (0.0, -5.03622e-04, -9.27314e-06, -6.04749e-07, 0.0),
    7: (0.0, -1.37694e-04, -9.18372e-06, -5.22518e-07, 0.0),
    17: (0.0, 2.86793e-04, 5.56408e-06, 4.77748e-08, 1.2574e-09),
    18: (0.0, 4.3e-04, 7e-06, 2e-07, 1e-09),
}  # fmt: skip


def rows(d4, d14, d16, d18):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (-58.252, 0.69, (1.76802, 49.24)),  # 1
        (7.349, 3.1, None),
        (9.916, 2.0, (2.00179, 19.31)),
        (13.854, d4, None),
        (INF, 0.0, None),  # 5: stop
        (9.029, 1.8, (1.51633, 64.14)),
        (-93.008, 0.05, None),
        (30.0, 2.17, (1.497, 81.54)),
        (-16.435, 0.05, None),
        (9.171, 2.29, (1.85135, 40.1)),  # 10
        (-73.87, 0.5, (2.0033, 28.27)),
        (5.453, 1.1, None),
        (70.957, 1.3, (1.497, 81.54)),
        (-25.063, d14, None),
        (-14.958, 0.74, (1.497, 81.54)),  # 15
        (-31.945, d16, None),
        (13.56, 2.78, (1.77377, 47.17)),
        (112.969, d18, None),
        (INF, 0.5, (1.53996, 59.45)),
        (INF, 0.5, None),  # 20
        (INF, 0.49, (1.51633, 64.14)),
        (INF, 0.36, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8049969B2/example-3")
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
    # From surface 18, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[17:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
