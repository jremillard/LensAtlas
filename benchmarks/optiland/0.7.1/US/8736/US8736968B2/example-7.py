"""US8736968B2/example-7: zoom lens, 20 elements, 28.8 to 292 mm, f/3.6 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d14, d23, d28, d35
    1: (28.8, 3.6, 38.3, 2.025, 29.61, 2.683, 7.07, 38.460254),
    2: (95.2, 5.5, None, 37.999, 13.247, 7.326, 2.427, 61.652381),
    3: (292.0, 6.0, None, 65.479, 1.208, 8.459, 1.293, 76.606357),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (3.881, 5.5213e-07, -3.4799e-09, -1.0831e-11, 8.3083e-14),
    27: (-0.3867, 3.3743e-06, 1.0271e-08, 0.0, 0.0),
    34: (-0.1912, -6.7721e-06, 1.472e-08, -2.0115e-11, 0.0),
}  # fmt: skip


def rows(d5, d14, d23, d28, d35):
    """Surfaces 1 to 35: radius, thickness, (index, Abbe number)."""
    return [
        (138.8204, 1.0, (1.85026, 32.35)),  # 1
        (69.6255, 9.9, (1.49782, 82.52)),
        (-1121.4726, 0.1, None),
        (66.5234, 6.5, (1.603, 65.47)),
        (364.228, d5, None),  # 5
        (77.5565, 0.101, (1.55389, 38.09)),
        (69.1985, 1.003, (1.804, 46.58)),
        (17.7505, 7.303, None),
        (-45.2772, 1.0, (1.816, 46.63)),
        (64.3914, 0.149, None),  # 10
        (34.694, 4.7, (1.84666, 23.77)),
        (-46.1405, 1.178, None),
        (-27.3129, 1.0, (1.816, 46.63)),
        (-2388.7913, d14, None),
        (INF, 0.5, None),  # 15: stop
        (240.3547, 2.7, (1.618, 63.38)),
        (-48.3097, 0.1, None),
        (32.2344, 4.0, (1.603, 65.47)),
        (-65.8684, 1.0, (1.85026, 32.35)),
        (163.3971, 0.3, None),  # 20
        (28.9156, 1.5, (1.85026, 32.35)),
        (16.0863, 5.7, (1.5168, 64.12)),
        (-90.6196, d23, None),
        (-353.6058, 1.0, (1.7725, 49.61)),
        (13.7394, 2.967, (1.801, 34.96)),  # 25
        (49.7586, 5.375, None),
        (-18.4961, 1.0, (1.72916, 54.66)),
        (-30.5221, d28, None),
        (258.3375, 5.299, (1.5168, 64.12)),
        (-21.7751, 0.1, None),  # 30
        (71.6589, 6.791, (1.51823, 58.89)),
        (-19.3953, 1.0, (1.816, 46.63)),
        (-37.156, 1.917, None),
        (-22.1994, 1.0, (1.79668, 45.34)),
        (-69.8232, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8736968B2/example-7")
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
