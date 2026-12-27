"""US9459433B2/example-6: zoom lens, 16 elements, 40.8 to 147 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d19, d22, d24
    1: (40.8, 2.88, 15.455, 2.34098, 50.26307, 2.66816, 17.34047, 2.73571),
    2: (77.27, 2.88, None, 34.50748, 23.99478, 4.95293, 14.07832, 2.81059),
    3: (147.0, 2.88, None, 58.1265, 2.0, 4.50967, 18.29205, 2.42016),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -1.5171e-06, 1.1539e-08, -3.1786e-12, 1.9839e-13),
    14: (0.0, 1.0771e-05, 1.2721e-08, -1.3493e-11, 2.5624e-13),
    22: (-0.1328, -1.1938e-06, 4.5239e-09, -4.0899e-11, 6.4284e-14),
    25: (-0.8952, 1.413e-06, -1.221e-09, -3.8678e-12, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d22, d24):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (149.7532, 2.6, (1.7847, 26.29)),  # 1
        (92.0959, 7.13, (1.497, 81.61)),
        (-543.5955, 0.15, None),
        (116.3793, 5.26, (1.497, 81.61)),
        (INF, d5, None),  # 5
        (-198.3662, 3.27, (1.8081, 22.76)),
        (-55.3083, 1.6, (1.48749, 70.23)),
        (32.8388, 2.53, (1.8, 29.84)),
        (40.4495, 4.51, None),
        (-46.4774, 1.5, (1.83481, 42.73)),  # 10
        (INF, d11, None),
        (INF, 1.5, None),  # 12: stop
        (39.7338, 5.95, (1.497, 81.61)),
        (-88.2841, 8.36, None),
        (70.0524, 1.5, (1.84666, 23.78)),  # 15
        (32.5908, 6.83, (1.59282, 68.63)),
        (-54.5203, 0.15, None),
        (116.4107, 3.41, (1.497, 81.61)),
        (-95.2276, d19, None),
        (1154.3052, 2.08, (1.92286, 18.9)),  # 20
        (-81.1301, 1.0, (1.7432, 49.29)),
        (22.0464, d22, None),
        (-540.5144, 1.0, (1.62004, 36.26)),
        (28.0696, d24, None),
        (31.5339, 11.06, (1.8061, 40.88)),  # 25
        (-21.8578, 1.3, (1.64769, 33.79)),
        (INF, 25.4228, None),
        (INF, 4.0, (1.51633, 64.14)),
        (INF, 0.8, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9459433B2/example-6")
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
    # From surface 26, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[25:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
