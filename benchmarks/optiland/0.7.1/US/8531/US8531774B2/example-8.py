"""US8531774B2/example-8: viewfinder eyepiece, 3 lenses, 24.0 to 25.4 mm. Optiland 0.7.1."""

import json
import math

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
DISPLAY = 6.6  # largest height
STOP = 13

POSITIONS = {  # d6, d8
    "minus1": (2.89086, 0.67841),
    "plus1": (2.5179, 1.05138),
    "minus3": (3.29902, 0.30326),
}

ASPHERES = {  # surface: K, A4, A6 and so on
    4: (0, 7.4613e-05, -1.2842e-06),
    7: (0.1548, 1.9589e-04, -6.7688e-06, 4.2887e-08, 1.2388e-09),
    8: (0, -3.0889e-05, -3.3612e-06, 4.7873e-08),
    9: (0.4191, -3.3388e-04, 2.673e-06, -9.3189e-09),
    10: (-1.2504, 5.2741e-06, 3.2098e-07, 1.2267e-08),
}


def rows(d6, d8):
    """Surfaces 1 to 13: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 2.2, (1.51633, 64.14)),  # 1: display
        (INF, 2.1695, None),
        (-28.3727, 2.9929, (1.5311, 55.91)),
        (-13.371, 0.3, None),
        (INF, 14.3, (1.5168, 64.2)),  # 5
        (INF, d6, None),
        (-10.3792, 1.9513, (1.58423, 30.49)),
        (54.4116, d8, None),
        (12.6148, 6, (1.5311, 55.91)),
        (-11.7019, 0.5, None),  # 10
        (INF, 1, (1.51633, 64.14)),
        (INF, 10.63, None),
        (INF, 0, None),  # 13: stop
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, first=1, object_distance=0.0, stop=STOP):
    lens = Optic("US8531774B2/example-8")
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
for element, first in enumerate((3, 7, 9), start=1):
    front, (radius, _, _) = table[first - 1 : first + 1]
    single = build([front, (radius, 0.0, None)], first, INF, 1)
    single.set_aperture("EPD", 1.0)
    single.fields.set_type("angle")
    single.fields.add(y=0)
    out[f"f_element{element}"] = value(single.paraxial.f2())
print(json.dumps(out))
