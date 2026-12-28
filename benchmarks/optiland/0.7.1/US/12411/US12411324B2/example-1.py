"""US12411324B2/example-1: zoom lens, 17 elements, 10.3 to 19.4 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d9, d10, d16, d28
    1: (10.3, 4.12, 62.03, 17.8, 1.3, 2.64, 5.26),
    2: (14.9, 4.12, 54.38, 7.34, 1.48, 2.46, 15.05),
    3: (19.4, 4.12, 48.12, 2.0, 1.5, 2.44, 24.61),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 8.54297e-06, -8.01798e-09, 1.13131e-11, -8.67813e-15, 4.66323e-18),
    5: (0.0, 8.35841e-05, -3.26135e-07, 5.57011e-10, 4.18922e-15, 0.0),
    6: (-1.40479, 1.30666e-04, -2.26421e-07, -1.41303e-09, 7.47871e-12, 0.0),
    28: (0.0, 3.33336e-05, 4.06563e-08, -2.92759e-10, 1.68963e-13, 0.0),
}  # fmt: skip


def rows(d9, d10, d16, d28):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (56.099, 3.5, (1.7725, 49.6)),  # 1
        (24.246, 8.52, None),
        (34.584, 2.3, (1.95375, 32.3)),
        (17.382, 8.52, None),
        (200.682, 2.3, (1.58313, 59.4)),  # 5
        (20.705, 10.73, None),
        (-101.447, 1.2, (1.497, 81.5)),
        (18.222, 4.62, (1.738, 32.3)),
        (478.584, d9, None),
        (INF, d10, None),  # 10: stop
        (23.744, 1.0, (1.92286, 18.9)),
        (10.96, 6.27, (1.79952, 42.2)),
        (673.725, 0.84, None),
        (-42.651, 1.0, (1.90043, 37.4)),
        (13.238, 5.04, (1.89286, 20.4)),  # 15
        (-61.427, d16, None),
        (25.139, 1.2, (2.001, 29.1)),
        (14.087, 4.82, (1.497, 81.5)),
        (19447.656, 0.15, None),
        (22.378, 6.5, (1.497, 81.5)),  # 20
        (-22.245, 0.2, None),
        (-49.519, 1.1, (1.90043, 37.4)),
        (46.1, 0.2, None),
        (21.126, 1.5, (2.001, 29.1)),
        (13.367, 7.91, (1.497, 81.5)),  # 25
        (-66.503, 1.4, None),
        (-27.449, 1.5, (1.854, 40.4)),
        (-60.322, d28, None),
        (-133.157, 4.74, (1.51633, 64.1)),
        (-40.481, 15.09, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12411324B2/example-1")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
