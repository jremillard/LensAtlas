"""US9995925B2/embodiment-1: lens with several focus positions, 3 elements, 54 mm, f/15.43.
Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1

POSITIONS = {  # focal length, F-number, half field, d1
    1: (54.0, 15.43, 44.6, 10.0),
    2: (54.0, 15.43, 39.29, 20.0),
    3: (54.0, 15.43, 34.74, 26.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -5.38982e-06, 9.26789e-09, -1.39354e-11, 6.77348e-15, 0.0),
    6: (0.0, 3.46712e-08, 2.77586e-10, -2.61351e-12, 2.81884e-15, -8.40445e-19),
    7: (0.0, 1.88792e-08, -5.57207e-10, -2.29416e-13, -8.72376e-17, 0.0),
}  # fmt: skip


def rows(d1):
    """Surfaces 1 to 7: radius, thickness, (index, Abbe number)."""
    return [
        (INF, d1, None),  # 1: stop
        (227.321, 12.75, (1.6968, 55.5)),
        (-41.564, 0.15, None),
        (-89.228, 4.0, (1.84666, 23.8)),
        (443.027, 1.74, None),  # 5
        (-5614.701, 15.4, (1.7725, 49.6)),
        (-65.143, 46.75, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9995925B2/embodiment-1")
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
