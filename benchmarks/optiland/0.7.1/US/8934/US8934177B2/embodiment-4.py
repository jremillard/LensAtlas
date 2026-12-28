"""US8934177B2/embodiment-4: zoom lens, 14 elements, 46.351 to 169.75 mm, f/4.12 to 5.77. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d10, d19, d21, d23, d25
    1: (46.3507, 4.12019, 13.2727, 1.2086, 27.834, 3.1788, 21.5762, 1.5, 16.151554),
    2: (88.6931, 4.94424, 6.8467, 15.3858, 13.6569, 5.5141, 15.5785, 5.1624, 16.151148),
    3: (169.7505, 5.7683, 3.5708, 27.7816, 1.2611, 2.6, 12.5326, 11.1224, 16.148404),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -7.53929e-06, 2.34563e-09, -1.57108e-10, -2.18254e-12),
    12: (0.0, 1.03152e-05, 1.26993e-08, -3.99096e-10, -9.17315e-13),
    17: (0.0, -2.15516e-05, -4.36232e-11, -1.25723e-09, 9.25701e-12),
}  # fmt: skip


def rows(d5, d10, d19, d21, d23, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (53.1279, 4.0001, (1.48749, 70.4)),  # 1
        (-523.9082, 0.15, None),
        (37.8671, 1.0, (1.85026, 32.3)),
        (25.6949, 4.9628, (1.497, 81.6)),
        (135.25, d5, None),  # 5
        (542.8284, 0.8, (1.8061, 33.3)),
        (13.9576, 2.675, (1.94595, 18)),
        (25.7371, 1.7696, None),
        (-48.0601, 0.7, (1.8042, 46.5)),
        (78.4353, d10, None),  # 10
        (20.9051, 4.6826, (1.73077, 40.5)),
        (-103.5247, 3.8806, None),
        (INF, 1.5, None),  # 13: stop
        (876.5738, 0.8, (1.90366, 31.3)),
        (15.9212, 3.8299, (1.48749, 70.4)),  # 15
        (-204.4819, 1.6, None),
        (21.0282, 5.0, (1.58913, 61.3)),
        (-20.6747, 0.7, (1.76182, 26.6)),
        (-33.14, d19, None),
        (71.1316, 0.7, (1.7725, 49.6)),  # 20
        (13.9464, d21, None),
        (-29.3855, 0.8, (1.8042, 46.5)),
        (270.348, d23, None),
        (58.1797, 5.0, (1.84666, 23.8)),
        (-50.7763, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8934177B2/embodiment-4")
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
