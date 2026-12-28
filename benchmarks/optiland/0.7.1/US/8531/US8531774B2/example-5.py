"""US8531774B2/example-5: viewfinder eyepiece, 3 lenses, 25.1 to 26.1 mm. Optiland 0.7.1."""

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
    "minus1": (15.17168, 1.0822),
    "plus1": (14.56704, 1.68683),
    "minus3": (15.76566, 0.48822),
}

ASPHERES = {  # surface: K, A4, A6 and so on
    4: (30.5132, 1.78e-04, 1.8101e-06),
    5: (0.4498, 4.3954e-05, 6.1075e-06, 3.7898e-08, 2.6573e-09),
    6: (3.1461, 9.7513e-05, 3.2423e-06),
    7: (1.8798, -6.4692e-05, 1.3465e-07),
    8: (-1.1552, 7.6612e-05, 1.8352e-07),
}


def rows(d4, d6):
    """Surfaces 1 to 11: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 1.2, (1.51633, 64.14)),  # 1: display
        (INF, 1.9149, None),
        (-40.4324, 2.7101, (1.5311, 55.91)),
        (-13.7943, d4, None),
        (-8.4978, 1.8, (1.58423, 30.49)),  # 5
        (-31.9916, d6, None),
        (19.2843, 4.7108, (1.5311, 55.91)),
        (-12.3869, 0.5, None),
        (INF, 1, (1.51633, 64.14)),
        (INF, 10.63, None),  # 10
        (INF, 0, None),  # 11: stop
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, first=1, object_distance=0.0, stop=STOP):
    lens = Optic("US8531774B2/example-5")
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
