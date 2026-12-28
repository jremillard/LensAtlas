"""US9140882B2/example-2: zoom lens, 15 elements, 4.05 to 176.3 mm, f/2.92 to 6.13. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d24, d27, d31
    1: (4.05, 2.92149, None, 0.89999, 35.8552, 5.87044, 3.85141, 0.529605),
    2: (10.8, 3.6918, 20.71051, 15.66279, 15.78868, 6.05623, 10.84013, 0.529253),
    3: (27.0015, 4.52268, 8.51524, 33.38827, 7.97902, 5.4583, 18.96356, 0.528742),
    4: (68.8, 5.02531, 3.37359, 48.83598, 3.5154, 5.4583, 23.46356, 0.528329),
    5: (176.29999, 6.13087, 1.29406, 57.34782, 1.85, 30.4258, 2.99607, 0.527143),
}

ASPHERES = {  # surface: K, A4, A6
    16: (0.4963, -1.34187e-04, -1.18081e-06),
    17: (0.0, -2.25423e-05, 1.01738e-06),
    21: (-3.1813, 1.15584e-04, 1.58804e-05),
    22: (9.0, 6.10576e-05, 1.47636e-05),
}  # fmt: skip


def rows(d7, d14, d24, d27, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (205.7425, 1.8, (1.910822, 35.25)),  # 1
        (65.3792, 4.8, (1.49782, 82.57)),
        (-797.7301, 0.2, None),
        (77.755, 3.1, (1.59319, 67.9)),
        (550.0717, 0.1, None),  # 5
        (46.5993, 3.4, (1.49782, 82.57)),
        (179.8303, d7, None),
        (132.308, 1.1, (1.883, 40.66)),
        (7.6749, 4.55, None),
        (-30.0399, 0.9, (1.7725, 49.62)),  # 10
        (29.2159, 0.2, None),
        (15.4674, 4.4, (1.80518, 25.45)),
        (-14.1735, 1.0, (1.883, 40.66)),
        (140.2237, d14, None),
        (INF, 0.75, None),  # 15: stop
        (10.2765, 2.5, (1.592014, 67.02)),
        (-80.6168, 0.2, None),
        (7.9413, 2.4, (1.49782, 82.57)),
        (-1870.5157, 0.9, (1.834, 37.18)),
        (6.4894, 1.6983, None),  # 20
        (14.7287, 1.9, (1.6935, 53.2)),
        (-89.407, 1.6715, None),
        (71.3882, 0.8, (1.83481, 42.73)),
        (22.8314, d24, None),
        (15.2687, 2.0, (1.48749, 70.32)),  # 25
        (-42.6302, 0.8, (1.801, 34.92)),
        (-1642.7065, d27, None),
        (INF, 0.21, (1.5168, 63.88)),
        (INF, 0.39, None),
        (INF, 0.5, (1.5168, 63.88)),  # 30
        (INF, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9140882B2/example-2")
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
