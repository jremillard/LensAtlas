"""US7907349B2/example-1: zoom lens, 10 elements, 5.1 to 48.87 mm, f/3.33 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d3, d8, d14, d16
    1: (5.1, 3.33, 41.06, 0.3, 16.96, 5.94, 2.71),
    2: (15.8, 5.1, None, 9.4, 8.46, 15.64, 2.4),
    3: (48.87, 6.0, None, 18.97, 1.9, 20.8, 3.24),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 1.03804e-05, -1.02698e-08, -8.00039e-12, 1.50912e-15, 0.0),
    4: (0.0, -4.52213e-04, 8.56273e-06, -5.56902e-08, -1.94709e-10, 4.88514e-12),
    5: (0.0, -5.70574e-04, -1.64501e-05, 1.28041e-06, -7.5931e-08, 1.11182e-09),
    8: (0.0, -2.75387e-04, -7.5694e-07, -3.28406e-07, 2.12073e-08, -5.44677e-10),
    10: (0.0, 8.55249e-05, -3.58589e-06, 8.9169e-06, -8.43495e-07, 5.3316e-08),
    11: (0.0, 1.13563e-03, 1.32759e-05, 1.21566e-05, -8.66874e-07, 7.53339e-08),
    17: (0.0, -6.75878e-04, 3.47904e-05, -3.62323e-06, 6.43945e-08, 0.0),
    18: (0.0, 1.33179e-03, -1.05913e-04, 8.70045e-08, 3.74188e-08, 0.0),
}  # fmt: skip


def rows(d3, d8, d14, d16):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (22.88, 1.0, (1.92286, 20.88)),  # 1
        (18.175, 3.9, (1.59201, 67.02)),
        (-99.663, d3, None),
        (-1218.302, 0.8, (1.85135, 40.1)),
        (5.411, 3.1, None),  # 5
        (-37.75, 1.72, (1.94595, 17.98)),
        (-11.516, 0.7, (1.864, 40.58)),
        (-33.269, d8, None),
        (INF, 0.0, None),  # 9: stop
        (5.354, 2.64, (1.58313, 59.46)),  # 10
        (-36.258, 0.1, None),
        (7.514, 1.8, (1.497, 81.54)),
        (-6.197, 0.44, (1.60342, 38.03)),
        (4.047, d14, None),
        (19.124, 2.62, (1.497, 81.54)),  # 15
        (-17.629, d16, None),
        (46.247, 1.2, (1.5254, 55.78)),
        (-43.739, 0.3, None),
        (INF, 0.4, (1.51633, 64.14)),
        (INF, 0.5, None),  # 20
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7907349B2/example-1")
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
    # From surface 18, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[17:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
