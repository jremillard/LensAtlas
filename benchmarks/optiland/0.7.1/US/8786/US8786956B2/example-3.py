"""US8786956B2/example-3: zoom lens, 10 elements, 9.225 to 17.55 mm, f/3.6 to 4.51. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d16, d18, d22
    1: (9.225, 3.6, 49.536, 23.155, 2.732, 3.958, 2.000777),
    2: (12.728, 3.973, None, 10.953, 6.332, 4.363, 2.00013),
    3: (17.55, 4.506, None, 2.214, 11.042, 5.191, 1.999546),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.2174e-04, -9.26923e-07, 4.5858e-09, -1.36607e-11, 2.20118e-14, -1.45367e-17),
    2: (0.0, 1.16298e-04, -4.63113e-07, -8.54057e-09, 1.15696e-10, -6.03818e-13, 1.11559e-15),
    16: (0.0, 1.81656e-04, -3.48179e-07, 6.53116e-08, -1.73296e-09, 1.46747e-11, 0.0),
}  # fmt: skip


def rows(d6, d16, d18, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (180.801, 2.6, (1.8086, 40.41)),  # 1
        (20.039, 7.209, None),
        (-47.678, 1.2, (1.6968, 55.48)),
        (14.607, 5.558, None),
        (29.599, 3.665, (1.90366, 31.31)),  # 5
        (414.421, d6, None),
        (16.071, 2.282, (1.51823, 58.96)),
        (-45.013, 1.5, None),
        (INF, 6.234, None),  # 9: stop
        (-12.029, 1.4, (1.834, 37.35)),  # 10
        (-127.549, 0.3, None),
        (11.631, 0.7, (1.7725, 49.65)),
        (7.832, 5.127, (1.497, 81.61)),
        (-13.83, 0.3, None),
        (78.034, 1.5, (1.58313, 59.38)),  # 15
        (-892.044, d16, None),
        (36.655, 0.8, (1.91082, 35.25)),
        (19.197, d18, None),
        (33.893, 2.448, (1.48749, 70.45)),
        (-3128.736, 11.0, None),  # 20
        (INF, 3.0, (1.5168, 64.2)),
        (INF, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8786956B2/example-3")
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
