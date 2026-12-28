"""US11061203B2/example-5: zoom lens, 13 elements, 12.35 to 49.4 mm, f/1.75 to 4.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d15, d18, d23, d25
    1: (12.35, 1.75, 41.04, 47.29, 1.32, 3.04, 7.96, 4.35),
    2: (25.22, 2.8, 23.08, 24.7, 11.75, 22.55, 2.45, 2.5),
    3: (49.4, 4.3, 12.28, 2.12, 37.68, 17.99, 3.65, 2.51),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, -1.37943e-05, 1.52797e-08, -3.30276e-10, 1.07445e-12, -3.19201e-15),
    9: (0.0, -5.46849e-06, 8.5755e-09, -1.9276e-10, 2.46482e-13, -9.05382e-16),
}  # fmt: skip


def rows(d6, d15, d18, d23, d25):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (112.811, 2.0, (1.83481, 42.7)),  # 1
        (20.099, 11.89, None),
        (-62.666, 1.5, (1.48749, 70.2)),
        (77.366, 1.74, None),
        (54.454, 2.91, (1.89286, 20.4)),  # 5
        (205.299, d6, None),
        (INF, 0.7, None),  # 7: stop
        (43.896, 6.53, (1.58313, 59.4)),
        (-69.739, 4.0, None),
        (26.4, 4.7, (1.497, 81.5)),  # 10
        (-94.06, 1.56, None),
        (228.921, 0.9, (1.90366, 31.3)),
        (22.739, 1.76, None),
        (54.004, 3.13, (1.497, 81.5)),
        (-36.481, d15, None),  # 15
        (-26.173, 0.8, (1.497, 81.5)),
        (165.823, 2.45, (1.68893, 31.1)),
        (-167.6, d18, None),
        (38.603, 5.05, (1.83481, 42.7)),
        (-809.243, 1.2, (1.68893, 31.1)),  # 20
        (22.712, 0.63, None),
        (23.639, 6.3, (1.497, 81.5)),
        (-28.529, d23, None),
        (-22.779, 1.0, (1.497, 81.5)),
        (-617.158, d25, None),  # 25
        (INF, 1.2, (1.51633, 64.1)),
        (INF, 4.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11061203B2/example-5")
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
