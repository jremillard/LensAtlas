"""US10133042B2/data-2: zoom lens, 15 elements, 4.41 to 154 mm, f/1.65 to 4.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d21, d24
    1: (4.41, 1.65, 34.23, 0.6, 28.76, 7.43, 2.64),
    2: (43.36, 2.94, 3.96, 23.37, 5.99, 2.28, 7.78),
    3: (154.0, 4.9, 1.12, 28.36, 1.0, 9.38, 0.69),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (-0.570653, -1.19024e-05, -5.25474e-08, 1.89021e-09),
    17: (-276.204, 5.71529e-06, 1.42548e-07, 0.0),
    22: (-1.66727, 2.80706e-05, -4.99735e-07, 0.0),
}  # fmt: skip


def rows(d7, d14, d21, d24):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (57.514, 1.25, (1.85478, 24.8)),  # 1
        (36.014, 5.32, (1.497, 81.5)),
        (582.599, 0.1, None),
        (39.626, 3.39, (1.497, 81.5)),
        (165.433, 0.1, None),  # 5
        (30.15, 3.03, (1.59522, 67.7)),
        (73.113, d7, None),
        (84.826, 0.45, (2.001, 29.1)),
        (6.148, 3.07, None),
        (-19.284, 0.4, (1.95375, 32.3)),  # 10
        (62.91, 0.19, None),
        (12.659, 2.69, (1.95906, 17.5)),
        (-13.79, 0.4, (2.001, 29.1)),
        (30.488, d14, None),
        (INF, 1.0, None),  # 15: stop
        (11.41, 4.42, (1.85135, 40.1)),
        (-119.01, 0.2, None),
        (43.557, 0.8, (2.001, 29.1)),
        (10.352, 1.98, None),
        (89.298, 1.98, (1.497, 81.5)),  # 20
        (-25.767, d21, None),
        (11.347, 3.38, (1.55332, 71.7)),
        (-12.686, 0.5, (1.94595, 18)),
        (-17.298, d24, None),
        (117.959, 0.5, (1.883, 40.8)),  # 25
        (7.495, 1.43, None),
        (INF, 10.5, (1.95375, 32.3)),
        (INF, 0.3, None),
        (13.143, 1.95, (1.6968, 55.5)),
        (-22.172, 4.0, None),  # 30
        (INF, 1.4, (1.51633, 64.1)),
        (INF, 0.82, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10133042B2/data-2")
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
    # From surface 30, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[29:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
