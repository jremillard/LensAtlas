"""US8542446B2/embodiment-2: zoom lens, 14 elements, 4.45 to 49.084 mm, f/3.44 to 6.16. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 21

POSITIONS = {  # focal length, F-number, half field, d6, d12, d21, d23, d27
    1: (4.4498, 3.44101, 42.8989, 0.3, 19.1524, 1.6677, 2.7478, 0.487193),
    2: (14.85, 4.73422, None, 8.1432, 6.157, 4.6342, 3.9176, 0.486716),
    3: (49.0837, 6.16062, None, 17.4571, 0.3, 6.6017, 5.2743, 0.455779),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -6.8226e-04, 3.42662e-05, -7.06863e-07, 5.24073e-09, 0.0),
    8: (0.0, -8.55257e-04, -2.08462e-06, 2.57595e-06, -7.8671e-08, 0.0),
    13: (0.0, -7.38915e-04, 6.12372e-06, -7.45037e-06, 7.92758e-07, -5.225e-08),
    14: (0.0, 1.71678e-04, 7.80329e-06, -4.99088e-06, 3.22395e-07, -2.42946e-08),
    24: (0.0, -4.14254e-04, 1.04417e-04, -5.96937e-06, 1.472e-07, -3.27839e-09),
    25: (0.0, -8.5074e-04, 9.56957e-05, -5.15879e-06, 3.50417e-08, 0.0),
}  # fmt: skip


def rows(d6, d12, d21, d23, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (31.0832, 0.75, (1.84666, 23.8)),  # 1
        (20.5466, 0.01, (1.56732, 42.8)),
        (20.5466, 2.6455, (1.497, 81.6)),
        (152.8588, 0.15, None),
        (24.6383, 1.6628, (1.72916, 54.7)),  # 5
        (107.3048, d6, None),
        (49.1549, 0.5, (1.87702, 37)),
        (5.5424, 3.719, None),
        (-10.6489, 0.3, (1.72916, 54.7)),
        (112.5609, 0.2246, None),  # 10
        (20.7143, 1.2904, (1.94595, 18)),
        (-81.8186, d12, None),
        (5.4368, 1.8713, (1.58332, 59.1)),
        (-22.3622, 0.4026, None),
        (6.5788, 1.4536, (1.497, 81.6)),  # 15
        (46.9102, 0.01, (1.56732, 42.8)),
        (46.9102, 0.3, (1.90366, 31.3)),
        (4.1736, 0.3041, None),
        (7.923, 1.0735, (1.52996, 55.8)),
        (-15.7198, 0.4, None),  # 20
        (INF, d21, None),  # 21: stop
        (19.4014, 0.5, (1.883, 40.8)),
        (5.5605, d23, None),
        (9.905, 2.2741, (1.52996, 55.8)),
        (-84.4941, 2.2577, None),  # 25
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8542446B2/embodiment-2")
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
