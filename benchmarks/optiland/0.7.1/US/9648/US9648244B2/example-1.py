"""US9648244B2/example-1: zoom lens, 21 elements, 7.8 to 170.11 mm, f/1.8 to 2.68. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 24

POSITIONS = {  # focal length, F-number, half field, d11, d18, d21, d23
    1: (7.8, 1.8, 35.19, 0.39, 60.06, 6.57, 3.75),
    2: (12.5, 1.8, 23.75, 14.64, 33.52, 11.41, 11.19),
    3: (25.8, 1.8, 12.03, 33.23, 13.48, 15.95, 8.1),
    4: (114.22, 1.8, 2.76, 53.26, 6.97, 8.59, 1.93),
    5: (170.11, 2.68, 1.85, 55.49, 11.78, 1.42, 2.06),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    23: (-0.695534, 1.29096e-06, 3.74923e-10, 5.46374e-12, -1.71339e-14, 9.53627e-18),
}  # fmt: skip


def rows(d11, d18, d21, d23):
    """Surfaces 1 to 40: radius, thickness, (index, Abbe number)."""
    return [
        (-190.007, 2.3, (1.72047, 34.7)),  # 1
        (156.768, 4.87, None),
        (694.892, 2.2, (1.84666, 23.8)),
        (275.524, 8.7, (1.43875, 94.9)),
        (-179.515, 0.4, None),  # 5
        (166.357, 10.9, (1.43387, 95.1)),
        (-137.515, 7.02, None),
        (130.075, 7.65, (1.5924, 68.3)),
        (-477.969, 0.15, None),
        (62.052, 6.2, (1.72916, 54.7)),  # 10
        (125.67, d11, None),
        (65.339, 1.0, (1.883, 40.8)),
        (14.55, 6.16, None),
        (-44.448, 6.77, (1.80809, 22.8)),
        (-12.423, 0.75, (1.883, 40.8)),  # 15
        (88.606, 0.18, None),
        (30.523, 2.44, (1.6668, 33)),
        (92.261, d18, None),
        (-37.712, 0.75, (1.757, 47.8)),
        (67.757, 2.32, (1.84649, 23.9)),  # 20
        (-717.851, d21, None),
        (93.745, 4.84, (1.64, 60.1)),
        (-45.035, d23, None),
        (INF, 2.0, None),  # 24: stop
        (57.027, 5.85, (1.51742, 52.4)),  # 25
        (-43.946, 1.0, (1.834, 37.2)),
        (-350.477, 36.0, None),
        (-32.968, 2.49, (1.51633, 64.1)),
        (-28.481, 1.07, None),
        (257.953, 0.8, (1.801, 35)),  # 30
        (35.293, 5.41, (1.50127, 56.5)),
        (-111.395, 0.15, None),
        (87.276, 7.05, (1.48749, 70.2)),
        (-24.36, 0.85, (1.883, 40.8)),
        (-85.479, 0.29, None),  # 35
        (63.992, 4.98, (1.51633, 64.1)),
        (-49.586, 4.5, None),
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.51633, 64.1)),
        (INF, 6.99, None),  # 40
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9648244B2/example-1")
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
    # From surface 37, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[36:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
