"""US8531774B2/example-1: viewfinder eyepiece, 3 lenses, 25.3 to 25.9 mm. Optiland 0.7.1."""

import json
import math

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
DISPLAY = 6  # largest height
STOP = 11

POSITIONS = {  # d4, d6
    "minus1": (14.95511, 1.04941),
    "plus1": (14.2643, 1.74022),
    "minus3": (15.63614, 0.36838),
}

ASPHERES = {  # surface: K, A4, A6 and so on
    4: (0, 3.6139e-05, -3.2921e-07, 1.7284e-09),
    5: (0.0778, 6.8222e-04, -1.0265e-05, 1.5609e-07, -2.4958e-09),
    6: (2.9954, 5.2026e-04, -7.0379e-06),
    7: (1.4668, -1.134e-04, 1.1113e-07),
    8: (-1.1538, 4.6687e-05, -5.7404e-07, 1.2553e-08),
}


def rows(d4, d6):
    """Surfaces 1 to 11: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 1.2, (1.51633, 64.14)),  # 1: display
        (INF, 3.0104, None),
        (-42.803, 4.8686, (1.5311, 55.91)),
        (-13.2295, d4, None),
        (-10.6971, 1, (1.63493, 23.9)),  # 5
        (-42.9566, d6, None),
        (16.5376, 6.9358, (1.5311, 55.91)),
        (-15.6307, 0.5, None),
        (INF, 1, (1.51633, 64.14)),
        (INF, 10.63, None),  # 10
        (INF, 0, None),  # 11: stop
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, first=1, object_distance=0.0, stop=STOP):
    lens = Optic("US8531774B2/example-1")
    lens.surfaces.add(index=0, thickness=object_distance)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i + first - 1 in ASPHERES:
            conic, *terms = ASPHERES[i + first - 1]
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
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


out = {}
for name, spaces in POSITIONS.items():
    lens = build(rows(*spaces))
    lens.set_aperture("float_by_stop_size", 8.0)
    lens.fields.set_type("object_height")
    lens.fields.add(y=0)
    lens.fields.add(y=DISPLAY)
    out[f"f_{name}"] = value(lens.paraxial.f2())
    y, u = lens.paraxial.marginal_ray()
    out[f"dioptre_{name}"] = -1000 * value(u[STOP]) / value(y[STOP])
    lens.ray_tracer.set_aiming("robust")
    try:
        chief = lens.trace_generic(0, 1, 0, 0, WAVELENGTH)
        angle = 2 * math.degrees(math.atan2(abs(value(chief.M)), value(chief.N)))
    except ValueError:  # no ray found through the center of the stop
        angle = math.nan
    out[f"angle_{name}"] = angle

table = rows(*POSITIONS["minus1"])
for element, first in enumerate((3, 5, 7), start=1):
    front, (radius, _, _) = table[first - 1 : first + 1]
    single = build([front, (radius, 0.0, None)], first, INF, 1)
    single.set_aperture("EPD", 1.0)
    single.fields.set_type("angle")
    single.fields.add(y=0)
    out[f"f_element{element}"] = value(single.paraxial.f2())
print(json.dumps(out))
