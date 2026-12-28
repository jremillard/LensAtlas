"""US11137583B2/example-3: zoom lens, 7 elements, 18.6 to 53.35 mm, f/3.63 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d11, d16
    1: (18.6, 3.63, 36.29, 54.99, 6.11, 38.56),
    2: (36.0, 5.88, 20.78, 15.5, 3.82, 56.39),
    3: (53.35, 5.88, 14.36, 2.37, 2.8, 73.67),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -3.48534e-05, 7.5779e-08, -8.37993e-10, 3.58698e-12, -5.66764e-15),
    4: (-0.279824, -5.36578e-05, 8.26563e-08, -1.29623e-09, 6.02379e-12, -1.1081e-14),
    12: (0.0, -6.61953e-05, -4.14241e-07, -7.76525e-09, 1.95146e-10, -1.57027e-12),
    13: (0.0, -1.85266e-05, -4.71949e-07, -6.57076e-09, 1.76371e-10, -1.28842e-12),
}  # fmt: skip


def rows(d6, d11, d16):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-224.165, 1.5, (1.59349, 67)),  # 1
        (21.217, 1.01, None),
        (18.508, 2.3, (1.5311, 55.9)),
        (15.081, 11.36, None),
        (36.541, 3.03, (1.84666, 23.8)),  # 5
        (55.499, d6, None),
        (INF, 0.11, None),  # 7: stop
        (19.754, 6.0, (1.497, 81.5)),
        (-56.443, 7.33, None),
        (-21.021, 0.55, (1.8, 29.8)),  # 10
        (-98.7, d11, None),
        (27.239, 3.0, (1.5311, 55.9)),
        (26.032, 1.77, None),
        (-80.035, 3.1, (1.48749, 70.2)),
        (-16.557, 0.1, None),  # 15
        (INF, d16, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11137583B2/example-3")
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
