"""US8125561B2/example-4: zoom lens, 10 elements, 4.424 to 20.2 mm, f/3.38 to 5.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d7, d11, d14, d19, d21
    1: (4.42436, 3.3781, 36.425, 0.26805, 5.30251, 3.56505, 3.33728, 0.82216),
    2: (9.46005, 4.5537, None, 2.74497, 2.83158, 1.60785, 3.73709, 2.36919),
    3: (20.20005, 5.4014, None, 5.43426, 0.12963, 0.5, 3.41463, 3.82216),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.8436, 4.9876e-04, -6.8388e-06, 0.0, 0.0),
    6: (-1.0399, 2.7188e-04, -5.6584e-06, 0.0, 0.0),
    7: (-1.0078, 4.6631e-04, -6.3127e-06, 0.0, 0.0),
    8: (5.0, -1.8561e-03, 4.5206e-04, 0.0, 0.0),
    9: (-2.2813, 4.2704e-03, -6.6223e-04, 0.0, 0.0),
    10: (-4.0597, 9.816e-03, -2.4322e-04, 0.0, 0.0),
    11: (-2.5434, -2.4515e-04, 1.0771e-03, 0.0, 0.0),
    12: (3.7311, -7.4039e-04, -1.2066e-05, 0.0, 0.0),
    15: (-0.6847, 2.2304e-03, 1.4534e-04, 0.0, 0.0),
    16: (1.6474, -2.0384e-03, 1.1739e-04, 0.0, 0.0),
    19: (4.6611, 1.0319e-02, 1.0557e-03, 7.9981e-05, 1.0618e-04),
    23: (-4.3505, -2.4066e-03, 4.4175e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d11, d14, d19, d21):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 0.0, None),  # 1
        (87.1574, 0.6, (1.82918, 24.06)),
        (8.7187, 1.275, None),
        (INF, 6.1, (1.91048, 31.32)),
        (INF, 0.2, None),  # 5
        (8.1672, 1.7719, (1.59412, 67.02)),
        (-9.4161, d7, None),
        (-7.8115, 0.6, (1.68082, 55.34)),
        (2.6513, 0.2807, None),
        (3.4523, 0.9209, (1.63895, 23.27)),  # 10
        (9.7438, d11, None),
        (10.6592, 0.6415, (1.53296, 55.69)),
        (INF, 0.2, None),
        (INF, d14, None),  # 14: stop
        (2.9479, 2.0144, (1.53296, 55.69)),  # 15
        (-17.6503, 0.05, None),
        (15.3556, 0.8748, (1.49846, 81.54)),
        (-8.1724, 0.5, (1.82918, 24.06)),
        (7.3367, d19, None),
        (-4.0377, 0.5, (1.83945, 42.71)),  # 20
        (-33.8712, d21, None),
        (-363.2748, 1.8703, (1.53296, 55.69)),
        (-3.2499, 0.0, None),
        (INF, 0.2, None),
        (INF, 0.3, (1.51825, 64.14)),  # 25
        (INF, 0.8, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8125561B2/example-4")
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
