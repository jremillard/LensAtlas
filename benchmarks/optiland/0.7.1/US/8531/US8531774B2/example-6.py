"""US8531774B2/example-6: viewfinder eyepiece, 3 lenses, 24.3 to 25.9 mm. Optiland 0.7.1."""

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
    "minus1": (3.30044, 1.04059),
    "plus1": (2.8357, 1.50533),
    "minus3": (3.75783, 0.5832),
}

ASPHERES = {  # surface: K, A4, A6 and so on
    4: (0, 6.0738e-05, -1.6702e-06),
    7: (0.1344, 4.1616e-04, -8.1728e-06, 1.898e-07, 1.1916e-09),
    8: (0, 9.5207e-05, -4.067e-06, 6.8437e-08),
    9: (0.6244, -6.4692e-05, 2.1669e-06),
    10: (-1.2482, 6.4885e-05, 3.8895e-07, 1.7318e-08),
}


def rows(d6, d8):
    """Surfaces 1 to 13: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 2.2, (1.51633, 64.14)),  # 1: display
        (INF, 1.7179, None),
        (-24.8, 2.6577, (1.5311, 55.91)),
        (-13.6244, 0.3, None),
        (INF, 14.3, (1.5168, 64.2)),  # 5
        (INF, d6, None),
        (-8.0864, 1.5879, (1.58423, 30.49)),
        (-49.8787, d8, None),
        (14.0228, 6, (1.5311, 55.91)),
        (-12.4951, 0.5, None),  # 10
        (INF, 1, (1.51633, 64.14)),
        (INF, 10.63, None),
        (INF, 0, None),  # 13: stop
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, first=1, object_distance=0.0, stop=STOP):
    lens = Optic("US8531774B2/example-6")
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
