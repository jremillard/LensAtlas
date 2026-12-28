"""US9753262B2/example-9: zoom lens, 10 elements, 12.88 to 48.46 mm, f/2.8 to 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15, d19, d21
    1: (12.88, 2.8, 35.45, 29.95, 2.14, 2.57, 2.68, 1.8),
    2: (22.96, 3.5, 24.5, 11.47, 2.6, 5.6, 3.27, 6.96),
    3: (48.46, 5.0, 13.07, 0.39, 5.12, 10.68, 15.52, 8.38),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 1.69508e-05, -8.67214e-08, 1.54993e-10),
    2: (0.0, -1.86267e-05, 9.27956e-09, -8.21305e-10),
    3: (0.0, 4.63009e-06, 7.80328e-08, -4.81936e-11),
    6: (-0.957758, 7.20168e-06, -3.3335e-08, 0.0),
    7: (0.0, 8.57196e-06, -4.53608e-08, 0.0),
    13: (0.0, 0.0, 4.26293e-08, 3.59218e-10),
    18: (0.0, -2.85668e-06, 1.21173e-06, -1.00968e-08),
    19: (0.0, 9.91742e-06, 8.92744e-07, -8.10319e-09),
}  # fmt: skip


def rows(d4, d13, d15, d19, d21):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (-48.464, 1.0, (1.85135, 40.1)),  # 1
        (15.692, 3.0, None),
        (50.083, 2.14, (2.00178, 19.3)),
        (-350.0, d4, None),
        (INF, -0.1, None),  # 5
        (19.235, 3.03, (1.76002, 35.7)),
        (-120.502, 0.5, None),
        (16.639, 3.12, (1.58868, 61.2)),
        (-436.095, 0.5, (1.87366, 23.6)),
        (14.869, 2.35, None),  # 10
        (INF, 7.58, None),  # 11: stop
        (26.441, 3.7, (1.60731, 60.1)),
        (-29.864, d13, None),
        (-19.155, 1.0, (1.6943, 30.2)),
        (-30.867, d15, None),  # 15
        (37.08, 1.78, (1.58698, 61.3)),
        (373.33, 1.9, None),
        (-17.777, 0.7, (1.85135, 40.1)),
        (131.738, d19, None),
        (56.907, 4.0, (1.87803, 35.3)),  # 20
        (-65.228, d21, None),
        (INF, 1.55, (1.51633, 64.1)),
        (INF, 2.32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9753262B2/example-9")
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
    # From surface 21, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[20:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
