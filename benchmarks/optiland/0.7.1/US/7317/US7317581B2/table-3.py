"""US7317581B2/table-3: ten-element fisheye zoom at three positions. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618

POSITIONS = {  # focal length, F-number, half field, d9, d19
    1: (9.99, 3.6, 89.0, 14.16, 38.970626),
    2: (12, 4, 70.9, 8.98, 43.587471),
    3: (16.1, 4.7, 51.2, 2.42, 53.009168),
}


def rows(d9, d19):
    """radius, thickness, (index, Abbe number) or None for surfaces 1 to 19."""
    return [
        (78.49, 1.9, (1.72916, 54.7)),
        (20.131, 11.31, None),
        (75.438, 1.5, (1.7725, 49.6)),
        (16.614, 9.11, None),
        (-221.111, 1.5, (1.883, 40.8)),
        (21.73, 0.7, None),
        (20.049, 8.5, (1.71736, 29.5)),
        (-15.35, 1.5, (1.883, 40.8)),
        (-80.922, d9, None),
        (INF, 1.2, None),  # 10: stop
        (38.56, 2.5, (1.66998, 39.3)),
        (-408.76, 0.8, None),
        (44.7, 13.03, (1.497, 81.6)),
        (-11.306, 2.87, (1.883, 40.8)),
        (-26.608, 1.3, None),
        (-134.343, 1.5, (1.80518, 25.4)),
        (33.503, 0.31, None),
        (57.904, 3.05, (1.6968, 55.5)),
        (-20.5, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


out = {}
for name, (focal, f_number, angle, *spaces) in POSITIONS.items():
    lens = Optic("US7317581B2/table-3")
    lens.surfaces.add(index=0, thickness=INF)
    table = rows(*spaces)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            is_stop=i == 10,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", focal / f_number)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(D, is_primary=True)
    out[f"f_{name}"] = value(lens.paraxial.f2())
    y, u = lens.paraxial.marginal_ray()
    out[f"bf_{name}"] = -value(y[-2]) / value(u[-2])
print(json.dumps(out))
