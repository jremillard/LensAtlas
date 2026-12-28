"""US7515352B2/example-1: zoom lens, 13 elements, 6.51 to 30.72 mm, f/3.67 to 4.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, d10, d15, d21, d28
    1: (6.51, 3.67, 1.19992, 12.2864, 8.98726, 2.98109),
    2: (18.81, 4.68, 8.623, 4.86332, 3.47774, 8.49052),
    3: (30.72, 4.55, 12.28629, 1.19995, 3.98915, 7.97915),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    8: (1.9632, 1.5523e-05, -6.5124e-09, 2.1823e-09, -3.2458e-11),
    12: (-3.1186, 0.00040357, -1.3338e-06, 0.0, 0.0),
    18: (-13.3215, 5.929e-05, -7.1222e-07, -8.6953e-08, 0.0),
    23: (-70.5236, -0.0010221, 7.4326e-05, -3.6168e-06, 7.4998e-08),
}  # fmt: skip


def rows(d10, d15, d21, d28):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (34.0078, 1.0, (1.84666, 23.78)),  # 1
        (11.92, 3.0, None),
        (INF, 6.0, (1.804, 46.57)),
        (INF, 0.0, (1.804, 46.57)),
        (INF, 6.0, (1.804, 46.57)),  # 5
        (INF, 0.2, None),
        (172.9183, 2.1, (1.62263, 58.19)),
        (-21.5758, 0.2, None),
        (16.2691, 2.2, (1.49782, 82.56)),
        (-78.0069, d10, None),  # 10
        (-29.6692, 0.8, (1.8208, 42.71)),
        (9.2335, 1.15, None),
        (-9.3606, 0.8, (1.754998, 52.32)),
        (10.527, 1.8, (1.84666, 23.78)),
        (-21.0946, d15, None),  # 15
        (INF, 0.2, None),  # 16: stop
        (7.5249, 2.2, (1.62263, 58.19)),
        (-33.6584, 0.2, None),
        (7.1581, 2.3, (1.603001, 65.44)),
        (-8.4228, 0.8, (1.882997, 40.76)),  # 20
        (5.4883, d21, None),
        (7.4598, 2.7, (1.51633, 64.06)),
        (-19.5058, 0.2, None),
        (10.6948, 2.8, (1.49782, 82.56)),
        (-7.0556, 0.8, (1.882997, 40.76)),  # 25
        (7.1661, 0.9, None),
        (8.2394, 1.8, (1.48749, 70.23)),
        (541.6317, d28, None),
        (INF, 1.65, (1.54437, 70.51)),
        (INF, 0.5, None),  # 30
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.7, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7515352B2/example-1")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
