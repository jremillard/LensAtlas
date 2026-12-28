"""US9979892B2/example-3: zoom lens, 24 elements, 10.21 to 117.8 mm, f/1.87 to 1.82. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 29

POSITIONS = {  # focal length, F-number, half field, d19, d28, d35, d40, d45
    1: (10.21, 1.87, 38.09, 1.3, 144.75, 45.3, 2.18, 1.0),
    2: (62.41, 1.9, 7.3, 97.61, 12.46, 58.99, 12.79, 12.68),
    3: (117.8, 1.82, 3.89, 120.22, 3.81, 59.99, 7.41, 3.08),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    21: (0.0670668, -1.67423e-06, 6.77529e-11, -5.26423e-12, 3.45588e-15),
    30: (0.0, -1.23692e-06, -9.05649e-11, -2.04338e-13, 0.0),
    43: (0.0, 9.51534e-07, 5.18087e-10, 1.65307e-13, 2.7047e-16),
}  # fmt: skip


def rows(d19, d28, d35, d40, d45):
    """Surfaces 1 to 48: radius, thickness, (index, Abbe number)."""
    return [
        (361.696, 3.8, (1.7725, 49.6)),  # 1
        (133.554, 25.16, None),
        (-686.009, 3.3, (1.713, 53.9)),
        (257.032, 20.25, None),
        (-302.504, 3.2, (1.62588, 35.7)),  # 5
        (157.527, 0.2, None),
        (159.231, 25.39, (1.84666, 23.8)),
        (-461.321, 5.0, None),
        (1924.191, 17.34, (1.497, 81.5)),
        (-192.662, 0.5, None),  # 10
        (304.32, 24.2, (1.497, 81.5)),
        (-136.783, 3.6, (1.7552, 27.5)),
        (-9381.687, 21.93, None),
        (4350.218, 11.2, (1.497, 81.5)),
        (-194.249, 0.2, None),  # 15
        (172.595, 8.7, (1.43387, 95.1)),
        (593.983, 0.2, None),
        (115.276, 9.89, (1.43387, 95.1)),
        (300.0, d19, None),
        (116.18, 1.8, (1.7725, 49.6)),  # 20
        (30.08, 11.75, None),
        (-41.394, 1.8, (1.5924, 68.3)),
        (134.631, 0.05, (1.61937, 19.2)),
        (68.092, 8.28, None),
        (-53.424, 2.95, (1.5924, 68.3)),  # 25
        (-77.843, 0.0, None),
        (207.766, 6.73, (1.76182, 26.6)),
        (-72.915, d28, None),
        (INF, 1.7, None),  # 29: stop
        (86.033, 3.57, (1.497, 81.5)),  # 30
        (957.032, 1.02, None),
        (257.468, 3.81, (1.76182, 26.6)),
        (-168.024, 0.1, None),
        (-255.067, 2.0, (1.7725, 49.6)),
        (108.09, d35, None),  # 35
        (396.052, 6.44, (1.618, 63.3)),
        (-78.716, 0.2, None),
        (343.311, 2.0, (1.7859, 44.2)),
        (43.519, 10.41, (1.497, 81.5)),
        (-161.27, d40, None),  # 40
        (-208.053, 8.56, (1.497, 81.5)),
        (-37.341, 1.8, (1.7725, 49.6)),
        (-232.948, 0.2, None),
        (74.674, 13.34, (1.43387, 95.1)),
        (-46.845, d45, None),  # 45
        (INF, 50.0, (1.6968, 55.5)),
        (INF, 19.0, (1.51633, 64.2)),
        (INF, 18.93, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9979892B2/example-3")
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
