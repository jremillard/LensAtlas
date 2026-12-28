"""US9904044B2/embodiment-11: zoom lens, 18 elements, 10 to 25 mm, f/2.67 to 2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d12, d15, d17, d23, d25, d33
    1: (10.0, 2.67, 55.95, 40.75, 0.47, 0.28, 15.77, 0.38, 40.002155),
    2: (15.0, 2.68, 44.61, 20.66, 10.45, 10.39, 13.7, 2.46, 40.004628),
    3: (25.0, 2.7, 30.63, 5.78, 9.01, 26.71, 7.09, 9.06, 40.003784),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (2.25376, 2.28704e-06, -6.70875e-10, 9.77567e-13, -9.03399e-16, 4.23368e-19),
    16: (-0.803251, -9.36601e-07, 8.10468e-09, -7.98653e-11, 3.52905e-13, -5.55071e-16),
    17: (0.488557, 8.32579e-07, 3.66737e-09, -4.26926e-11, 2.26611e-13, -4.00394e-16),
}  # fmt: skip


def rows(d12, d15, d17, d23, d25, d33):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (67.946, 2.8, (1.696797, 55.53)),  # 1
        (28.157, 13.53, None),
        (40.584, 1.89, (1.882997, 40.76)),
        (23.608, 15.83, None),
        (-78.101, 1.89, (1.834, 37.16)),  # 5
        (44.678, 8.13, None),
        (79.057, 4.47, (1.620041, 36.26)),
        (-248.175, 0.98, None),
        (91.566, 6.1, (1.548141, 45.79)),
        (-61.074, 0.94, None),  # 10
        (352.619, 1.68, (2.001, 29.13)),
        (67.819, d12, None),
        (47.93, 1.5, (2.00069, 25.46)),
        (30.99, 6.64, (1.531717, 48.84)),
        (-89.014, d15, None),  # 15
        (52.411, 6.3, (1.43875, 94.93)),
        (-52.471, d17, None),
        (INF, 2.09, None),  # 18: stop
        (-54.033, 1.0, (1.754998, 52.32)),
        (16.76, 4.73, (1.784696, 26.29)),  # 20
        (-80.459, 0.9, None),
        (-34.77, 1.0, (1.740999, 52.64)),
        (75.109, d23, None),
        (-182.656, 2.9, (1.496999, 81.54)),
        (-32.694, d25, None),  # 25
        (31.755, 4.61, (1.43875, 94.93)),
        (-66.019, 0.47, None),
        (37.171, 3.0, (1.43875, 94.93)),
        (389.443, 1.0, (1.799516, 42.22)),
        (23.611, 3.0, None),  # 30
        (28.993, 7.27, (1.43875, 94.93)),
        (-22.987, 0.8, (1.92286, 18.9)),
        (-40.782, d33, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9904044B2/embodiment-11")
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
