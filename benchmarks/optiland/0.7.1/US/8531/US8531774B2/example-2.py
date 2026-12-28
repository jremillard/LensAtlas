"""US8531774B2/example-2: viewfinder eyepiece, 3 lenses, 25.6 to 25.8 mm. Optiland 0.7.1."""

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
    "minus1": (16.30199, 1.09722),
    "plus1": (15.58175, 1.81746),
    "minus3": (17.00795, 0.39126),
}

ASPHERES = {  # surface: K, A4, A6 and so on
    4: (0, -1.7492e-05, 1.4131e-06, -1.2801e-08),
    5: (0.1, 8.4385e-04, -8.5325e-06, 6.2522e-08, -7.731e-10),
    6: (3.3033, 5.9983e-04, -6.8893e-06),
    7: (1.5701, -7.0983e-05, 2.444e-07),
    8: (-1.1551, 8.0714e-05, -1.4121e-06, 2.0254e-08),
}


def rows(d4, d6):
    """Surfaces 1 to 11: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 1.2, (1.51633, 64.14)),  # 1: display
        (INF, 5.2284, None),
        (100.0162, 3.8106, (1.5311, 55.91)),
        (-16.2113, d4, None),
        (-9.2408, 1.2275, (1.58423, 30.49)),  # 5
        (-29.8584, d6, None),
        (18.6248, 4.7108, (1.5311, 55.91)),
        (-16.0712, 0.5, None),
        (INF, 1, (1.51633, 64.14)),
        (INF, 10.63, None),  # 10
        (INF, 0, None),  # 11: stop
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, first=1, object_distance=0.0, stop=STOP):
    lens = Optic("US8531774B2/example-2")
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
