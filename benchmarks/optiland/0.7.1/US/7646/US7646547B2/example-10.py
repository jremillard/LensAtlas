"""US7646547B2/example-10: zoom lens, 7 elements, 6.8 to 19.6 mm, f/3.99 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4

POSITIONS = {  # focal length, F-number, half field, d3, d10, d12
    1: (6.8, 3.99, 34.045, 14.68, 7.03, 2.83),
    2: (13.73, 5.14, None, 4.75, 11.66, 2.66),
    3: (19.6, 6.0, None, 1.59, 17.17, 1.18),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.23221e-04, -3.54661e-06, 1.03494e-07, -9.58241e-10),
    3: (0.0, -5.10764e-05, 0.0, 0.0, 0.0),
    5: (0.0, -2.10331e-03, -1.14105e-04, -1.82025e-05, -2.69682e-06),
    7: (0.0, -6.08013e-04, -2.86534e-05, -2.29854e-05, 4.90151e-07),
    12: (0.0, 1.20316e-03, 7.08569e-06, -3.62446e-06, 2.66828e-07),
}  # fmt: skip


def rows(d3, d10, d12):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-12.658, 0.5, (1.497, 81.54)),  # 1
        (10.548, 1.15, (1.84666, 23.78)),
        (11.669, d3, None),
        (INF, -0.04, None),  # 4: stop
        (16.216, 1.6, (1.72916, 54.68)),  # 5
        (-20.0, 1.2, (1.497, 81.54)),
        (-4.309, 0.1, None),
        (-8.799, 1.75, (1.83481, 42.71)),
        (-9.613, 0.5, (1.76182, 26.52)),
        (-24.033, d10, None),  # 10
        (-63.929, 1.9, (1.8061, 40.92)),
        (46.967, d12, None),
        (INF, 0.4, (1.54771, 62.84)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),  # 15
        (INF, 0.4, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7646547B2/example-10")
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
    # From surface 12, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[11:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
