"""US9625686B2/example-4: zoom lens, 15 elements, 10.3 to 97.01 mm, f/3.5 to 5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d13, d22, d27
    1: (10.3, 3.5, 39.855, 2.328, 19.446, 6.199, 14.183067),
    2: (50.0, 5.2, None, 33.549, 5.642, 3.5, 36.029723),
    3: (97.01, 5.6, None, 45.003, 2.4, 3.615, 42.682452),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.55e-05, -9.41e-08, 2.04e-09, -1.22e-12),
    23: (0.0, -4.75e-05, 3.47e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d22, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (134.035, 1.6, (1.995973, 28.75)),  # 1
        (56.255, 5.824, (1.49782, 82.51)),
        (-238.373, 0.1, None),
        (50.086, 4.577, (1.772927, 50.05)),
        (242.611, d5, None),  # 5
        (57.243, 1.2, (1.878662, 37.67)),
        (8.942, 3.645, None),
        (-17.572, 1.2, (1.882997, 40.76)),
        (43.025, 0.1, None),
        (20.98, 3.779, (1.810399, 22.65)),  # 10
        (-15.077, 0.58, None),
        (-11.668, 1.2, (1.882997, 40.76)),
        (-30.843, d13, None),
        (22.438, 2.768, (1.75491, 52.33)),
        (-41.025, 0.5, None),  # 15
        (INF, 1.6, None),  # 16: stop
        (14.301, 3.206, (1.49782, 82.51)),
        (-21.553, 1.2, (1.970527, 23.71)),
        (96.06, 2.155, None),
        (-149.641, 1.2, (1.882794, 40.61)),  # 20
        (10.106, 2.398, (2.0023, 28.33)),
        (24.619, d22, None),
        (20.677, 3.184, (1.59319, 67.9)),
        (-23.793, 0.1, None),
        (610.6, 3.859, (1.605665, 39.91)),  # 25
        (-8.915, 1.2, (1.890148, 39.59)),
        (-90.902, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9625686B2/example-4")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
