"""US8049969B2/example-2: zoom lens, 8 elements, 4.53 to 30.44 mm, f/2.9 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d12, d14, d16
    1: (4.53, 2.9, 44.13, 27.1, 1.2, 2.1, 1.08),
    2: (14.89, 4.81, None, 4.85, 4.94, 6.0, 4.38),
    3: (30.44, 6.0, None, 1.75, 11.0, 13.96, 2.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 4.29137e-04, -4.50999e-06, 1.99488e-08, 0.0),
    2: (0.0, -2.03591e-04, 1.79654e-05, -3.02319e-07, -1.66204e-10),
    3: (0.0, -5.89201e-04, 1.10287e-05, 2.25865e-09, 0.0),
    4: (0.0, -3.39499e-04, 8.85413e-06, 1.07611e-07, 0.0),
    6: (0.0, -3.6e-04, -5.82345e-06, -1.09751e-08, 0.0),
    7: (0.0, 1.52781e-04, -3.97734e-06, 1.74356e-07, 0.0),
    15: (0.0, -4.96638e-05, 6.61631e-07, -1.17857e-07, -4.89841e-10),
    16: (0.0, 2.37635e-04, -3.15619e-06, -3.45943e-08, -1.4387e-09),
}  # fmt: skip


def rows(d4, d12, d14, d16):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (-74.085, 0.7, (1.85135, 40.1)),  # 1
        (7.515, 2.6, None),
        (8.681, 2.0, (2.00179, 19.31)),
        (12.705, d4, None),
        (INF, 0.0, None),  # 5: stop
        (6.637, 2.5, (1.497, 81.54)),
        (-17.171, 0.05, None),
        (6.183, 2.25, (1.85135, 40.1)),
        (42.241, 0.5, (2.0033, 28.27)),
        (3.861, 1.2, None),  # 10
        (8.97, 1.0, (1.497, 81.54)),
        (21.203, d12, None),
        (-7.462, 0.7, (1.497, 81.54)),
        (-18.924, d14, None),
        (15.416, 3.17, (1.51633, 64.14)),  # 15
        (-12.516, d16, None),
        (INF, 0.5, (1.53996, 59.45)),
        (INF, 0.5, None),
        (INF, 0.49, (1.51633, 64.14)),
        (INF, 0.36, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8049969B2/example-2")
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
