"""US9715092B2/embodiment-7: zoom lens, 10 elements, 1.1 to 5.51 mm, f/1.6 to 3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d8, d16, d18
    1: (1.1, 1.6, None, 27.47, 1.5, 1.52),
    2: (2.82, 2.3, None, 7.31, 5.97, 3.21),
    3: (5.51, 3.5, 42.6, 1.5, 7.08, 12.49),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.436427, -1.60904e-04, -1.70189e-06, 1.0308e-08, -2.33625e-09),
    11: (0.0, 6.18458e-05, -2.28778e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d16, d18):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (24.396, 1.1, (1.7725, 49.6)),  # 1
        (11.101, 4.55, None),
        (41.771, 0.75, (1.7725, 49.6)),
        (6.372, 7.37, None),
        (-20.443, 0.45, (1.6968, 55.5)),  # 5
        (10.652, 0.15, None),
        (10.135, 3.17, (1.95906, 17.5)),
        (29.037, d8, None),
        (INF, 1.0, None),  # 9: stop
        (15.418, 5.98, (1.6935, 53.2)),  # 10
        (-257.173, 1.62, None),
        (34.506, 0.4, (1.84666, 23.8)),
        (10.648, 2.25, (1.497, 81.5)),
        (-16.962, 0.15, None),
        (68.193, 1.24, (1.497, 81.5)),  # 15
        (-14.0, d16, None),
        (-37.064, 0.7, (1.7725, 49.6)),
        (-93.359, d18, None),
        (12.012, 2.17, (1.497, 81.5)),
        (-76.369, 2.0, None),  # 20
        (INF, 2.0, (1.51633, 64.1)),
        (INF, 1.49, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9715092B2/embodiment-7")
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
    # From surface 20, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[19:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
