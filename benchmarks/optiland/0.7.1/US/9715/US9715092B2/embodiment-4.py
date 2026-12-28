"""US9715092B2/embodiment-4: zoom lens, 10 elements, 1.54 to 12.3 mm, f/1.6 to 4.5. Optiland 0.7.1.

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
    1: (1.54, 1.6, None, 39.01, 1.5, 2.3),
    2: (2.55, 1.83, None, 21.44, 3.2, 3.38),
    3: (12.3, 4.5, 18.63, 1.5, 10.12, 22.81),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.00732309, -2.52328e-05, 2.49313e-07, -3.36977e-10, -5.62066e-12),
    11: (0.0, 1.64347e-04, 6.47698e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d16, d18):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (38.178, 1.6, (1.788, 47.4)),  # 1
        (14.433, 7.41, None),
        (37.22, 1.0, (1.788, 47.4)),
        (8.622, 11.38, None),
        (-21.875, 0.55, (1.755, 52.3)),  # 5
        (21.735, 0.18, None),
        (19.64, 1.9, (1.95906, 17.5)),
        (163.886, d8, None),
        (INF, 1.0, None),  # 9: stop
        (11.916, 6.0, (1.6935, 53.2)),  # 10
        (-422.86, 2.22, None),
        (24.068, 0.4, (1.84666, 23.8)),
        (8.682, 3.45, (1.497, 81.5)),
        (-16.004, 0.15, None),
        (374.184, 1.04, (1.497, 81.5)),  # 15
        (-78.545, d16, None),
        (-90.808, 0.7, (1.7725, 49.6)),
        (30.576, d18, None),
        (16.079, 2.08, (1.497, 81.5)),
        (-33.506, 2.0, None),  # 20
        (INF, 2.0, (1.51633, 64.1)),
        (INF, 1.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9715092B2/embodiment-4")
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
