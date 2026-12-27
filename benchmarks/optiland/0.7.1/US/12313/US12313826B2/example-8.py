"""US12313826B2/example-8: zoom lens, 16 elements, 4.43 to 346.51 mm, f/2.75 to 6.83. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d7, d15, d23, d26, d29, d33
    1: (4.43, 2.746, 43.249, 0.75, 58.597, 1.0, 8.328, 9.314, 0.400037),
    2: (13.187, 3.489, None, 29.576, 27.038, 10.725, 7.495, 6.709, 0.400133),
    3: (346.51, 6.835, None, 96.457, 1.75, 20.681, 24.39, 1.392, 0.405714),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, -3.03829e-05, -3.11384e-07, 8.41204e-09, 0.0),
    18: (0.0, 5.13608e-05, -3.72416e-07, 1.42105e-08, -5.31468e-11),
    27: (0.0, -7.86909e-06, 2.69411e-07, -4.51379e-09, 0.0),
}  # fmt: skip


def rows(d7, d15, d23, d26, d29, d33):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (635.18304, 2.3, (1.7859, 44.17)),  # 1
        (88.21131, 7.5, (1.437, 95.1)),
        (-295.14033, 0.1, None),
        (87.8257, 6.1, (1.49782, 82.57)),
        (1219.6567, 0.1, None),  # 5
        (90.98562, 4.7, (1.49782, 82.57)),
        (353.9211, d7, None),
        (61.45834, 1.0, (1.83481, 42.73)),
        (11.78636, 5.7, None),
        (-21.52038, 0.8, (1.83481, 42.73)),  # 10
        (108.15181, 0.1, None),
        (28.80632, 3.15, (1.92286, 20.88)),
        (-40.21061, 1.09, None),
        (-18.76071, 0.7, (1.65167, 56.24)),
        (322.64495, d15, None),  # 15
        (INF, 0.75, None),  # 16: stop
        (12.55338, 3.0, (1.55332, 71.68)),
        (-98.92515, 2.6, None),
        (23.66805, 1.0, (1.90366, 31.31)),
        (12.2704, 1.75, None),  # 20
        (16.93839, 0.5, (1.7859, 44.17)),
        (11.18664, 3.5, (1.49782, 82.57)),
        (-27.12612, d23, None),
        (-553.37396, 2.5, (1.53172, 48.78)),
        (-25.28953, 0.5, (1.49782, 82.57)),  # 25
        (15.03788, d26, None),
        (18.69956, 2.1, (1.58913, 61.22)),
        (-19.90834, 0.5, (1.71736, 29.57)),
        (-53.24372, d29, None),
        (INF, 0.21, (1.5168, 63.88)),  # 30
        (INF, 0.85, None),
        (INF, 0.5, (1.5168, 63.88)),
        (INF, d33, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12313826B2/example-8")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
