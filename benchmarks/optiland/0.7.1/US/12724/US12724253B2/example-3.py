"""US12724253B2/example-3: zoom lens, 10 elements, 3.64 to 17.85 mm, f/1.96 to 5.05. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d14, d18
    1: (3.64, 1.96, 56.24, 20.17, 0.81, 0.92),
    2: (10.16, 3.41, None, 4.99, 2.38, 8.98),
    3: (17.85, 5.05, None, 0.89, 5.54, 15.45),
}

ASPHERES = {  # surface: K, A4
    8: (-1.73438, -9.56202e-06),
    9: (-1.01922, 8.83438e-05),
}  # fmt: skip


def rows(d6, d14, d18):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (43.824, 0.66, (1.804, 46.5)),  # 1
        (9.455, 4.24, None),
        (-16.906, 0.6, (1.6993, 51.1)),
        (12.794, 0.26, None),
        (15.208, 1.89, (1.95906, 17.5)),  # 5
        (83.82, d6, None),
        (INF, 0.18, None),  # 7: stop
        (10.864, 2.35, (1.59201, 67)),
        (-26.966, 1.88, None),
        (14.568, 1.98, (1.95375, 32.3)),  # 10
        (-15.399, 0.87, (1.85478, 24.8)),
        (7.401, 3.3, None),
        (11.993, 2.1, (1.497, 81.5)),
        (-12.195, d14, None),
        (-26.067, 1.12, (1.92286, 18.9)),  # 15
        (-13.596, 0.99, None),
        (-9.228, 0.6, (2.001, 29.1)),
        (-25.318, d18, None),
        (12.116, 0.86, (1.8515, 40.8)),
        (17.551, 2.61, None),  # 20
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12724253B2/example-3")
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
