"""US8004585B2/embodiment-20: zoom lens, 19 elements, 12.4 to 58.002 mm, f/3.39 to 5.8. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d21, d31
    1: (12.4001, 3.39366, 44.3286, 0.3, 10.8135, 2.4012, 3.9461, 14.933565),
    2: (26.8181, 4.82419, None, 9.4198, 4.572, 2.3411, 0.3726, 27.815119),
    3: (58.0015, 5.80135, None, 24.2385, 1.1, 3.2012, 0.3774, 37.474993),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, 7.28351e-05, 7.45521e-07, -1.74222e-08, 3.98208e-10),
    16: (0.0, 1.57549e-05, 8.54823e-07, -4.95846e-08, 9.7772e-10),
    22: (-4.14123, 2.08375e-04, -1.78708e-06, 1.16736e-08, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d21, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (87.7122, 1.2, (1.84666, 23.8)),  # 1
        (42.9551, 0.01, (1.56732, 42.8)),
        (42.9551, 5.0042, (1.62299, 58.1)),
        (369.6299, 0.1, None),
        (39.9107, 4.3427, (1.72916, 54.7)),  # 5
        (155.5855, d6, None),
        (37.0208, 0.7, (1.883, 40.8)),
        (8.8325, 5.0025, None),
        (-20.4238, 0.7, (1.83481, 42.7)),
        (16.5792, 0.01, (1.56732, 42.8)),  # 10
        (16.5792, 3.7801, (1.84666, 23.8)),
        (-15.2803, 0.681, None),
        (-10.2396, 1.0, (1.8047, 41)),
        (-26.5531, d14, None),
        (45.4397, 1.5, (1.66547, 55.2)),  # 15
        (-30.0707, d16, None),
        (INF, 1.5, None),  # 17: stop
        (12.9242, 1.8633, (1.48749, 70.4)),
        (346.3733, 0.01, (1.56732, 42.8)),
        (346.3733, 0.6, (1.8061, 33.3)),  # 20
        (15.3068, d21, None),
        (12.365, 5.9088, (1.60602, 57.4)),
        (-35.2967, 0.1, None),
        (25.3262, 1.0, (1.84666, 23.8)),
        (12.4049, 5.3941, None),  # 25
        (77.103, 5.5881, (1.48749, 70.4)),
        (-8.126, 0.01, (1.56732, 42.8)),
        (-8.126, 0.7, (1.8042, 46.5)),
        (-46.7329, 0.1, None),
        (36.8566, 1.9841, (1.84666, 23.8)),  # 30
        (-341.264, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8004585B2/embodiment-20")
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
