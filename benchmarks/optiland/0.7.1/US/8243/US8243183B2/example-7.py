"""US8243183B2/example-7: zoom lens, 11 elements, 5.07 to 23.87 mm, f/3.52 to 4.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d6, d11, d12, d21, d23
    1: (5.07, 3.52, 40.085, 0.61, 8.71, 8.19, 2.79, 2.43),
    2: (11.7, 4.78, None, 6.43, 2.89, 5.23, 6.08, 2.1),
    3: (23.87, 4.84, None, 9.02, 0.29, 0.42, 10.79, 2.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.65, -7.23509e-05, 4.83028e-07, -1.10382e-08, -7.12765e-10),
    6: (0.516, 5.96254e-05, 5.61292e-07, 6.55934e-09, -7.55825e-10),
    7: (-0.007, -2.34549e-04, 1.82817e-05, -6.15815e-07, 1.54272e-09),
    8: (-21.56, -2.25555e-04, 2.1853e-05, -8.00407e-07, -1.78416e-09),
    13: (-0.329, -2.24749e-04, 2.47317e-06, 2.85706e-07, -1.67273e-08),
    14: (3.862, 4.59557e-04, 3.78736e-06, 3.55172e-07, -1.39226e-08),
}  # fmt: skip


def rows(d6, d11, d12, d21, d23):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (22.899, 0.6, (2.00069, 25.46)),  # 1
        (7.589, 3.01, None),
        (INF, 8.0, (1.84666, 23.78)),
        (INF, 0.2, None),
        (21.083, 2.76, (1.6779, 55.34)),  # 5
        (-11.996, d6, None),
        (-14.449, 0.48, (1.83481, 42.71)),
        (26.049, 0.35, None),
        (-6223.286, 1.38, (1.92286, 20.88)),
        (-10.824, 0.49, (1.883, 40.76)),  # 10
        (96.344, d11, None),
        (INF, d12, None),  # 12: stop
        (7.046, 3.1, (1.497, 81.54)),
        (-17.108, 0.1, None),
        (10.918, 2.8, (1.497, 81.54)),  # 15
        (-9.727, 0.25, None),
        (-9.954, 0.5, (1.7859, 44.2)),
        (-21.345, 0.1, None),
        (12.669, 2.05, (1.76182, 26.52)),
        (-7.446, 0.48, (2.00069, 25.46)),  # 20
        (4.4, d21, None),
        (-9085.208, 1.84, (1.51633, 64.14)),
        (-10.242, d23, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),  # 25
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8243183B2/example-7")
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
