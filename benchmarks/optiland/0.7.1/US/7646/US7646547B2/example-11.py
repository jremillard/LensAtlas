"""US7646547B2/example-11: zoom lens, 7 elements, 6.8 to 19.6 mm, f/3.99 to 6. Optiland 0.7.1.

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
    1: (6.8, 3.99, 34.015, 14.66, 7.06, 2.83),
    2: (13.73, 5.14, None, 4.74, 11.74, 2.67),
    3: (19.6, 6.0, None, 1.59, 17.23, 1.18),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 9.1316e-05, 2.72628e-07, 9.1743e-08, -1.73728e-09),
    2: (1.207, 1.95029e-04, -4.09681e-06, -3.66823e-07, 7.83972e-09),
    3: (0.0, 6.5763e-05, 0.0, 0.0, 0.0),
    5: (0.0, -2.0576e-03, -1.10415e-04, -1.71201e-05, -2.79258e-06),
    7: (0.0, -5.76651e-04, -2.39611e-05, -2.29215e-05, 4.40799e-07),
    12: (0.0, 1.21846e-03, -1.87774e-06, -2.39335e-06, 2.1972e-07),
}  # fmt: skip


def rows(d3, d10, d12):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-12.124, 0.5, (1.497, 81.54)),  # 1
        (11.109, 1.15, (1.84666, 23.78)),
        (12.23, d3, None),
        (INF, -0.04, None),  # 4: stop
        (15.848, 1.6, (1.72916, 54.68)),  # 5
        (-20.0, 1.2, (1.497, 81.54)),
        (-4.305, 0.1, None),
        (-8.555, 1.75, (1.83481, 42.71)),
        (-9.656, 0.5, (1.76182, 26.52)),
        (-22.922, d10, None),  # 10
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
    lens = Optic("US7646547B2/example-11")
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
