"""US12061324B2/example-7: zoom lens, 16 elements, 4.397 to 250.201 mm, f/3.35 to 7.17. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d22, d25, d28, d32
    1: (4.397, 3.354, 43.6, 0.5, 43.318, 1.0, 8.806, 5.59, 0.600044),
    2: (12.677, 4.256, None, 18.809, 19.648, 4.13, 8.909, 10.542, 0.59914),
    3: (250.201, 7.172, None, 61.777, 0.833, 8.17, 27.759, 3.684, 0.598557),
}

ASPHERES = {  # surface: K, A4, A6
    16: (-0.532, -1.37799e-06, -2.97638e-08),
    17: (0.0, 7.52375e-05, -3.72394e-07),
    26: (0.0, 2.3597e-05, 1.60894e-07),
}  # fmt: skip


def rows(d7, d14, d22, d25, d28, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (233.16059, 1.8, (1.8044, 39.61)),  # 1
        (63.31232, 5.65, (1.437, 95.1)),
        (-315.75938, 0.2, None),
        (75.70769, 3.5, (1.49782, 82.57)),
        (509.5212, 0.2, None),  # 5
        (54.53234, 4.1, (1.49782, 82.57)),
        (394.77865, d7, None),
        (1001.5272, 1.0, (1.788, 47.35)),
        (8.03857, 4.5, None),
        (-24.83933, 0.9, (1.83481, 42.73)),  # 10
        (53.48225, 0.2, None),
        (17.37996, 3.0, (1.92286, 20.88)),
        (-72.51614, 0.9, (1.91082, 35.25)),
        (48.65649, d14, None),
        (INF, 0.75, None),  # 15: stop
        (10.27226, 2.5, (1.55332, 71.68)),
        (-59.97135, 0.2, None),
        (10.93597, 2.1, (1.49782, 82.57)),
        (1249.1187, 0.8, (1.883, 40.66)),
        (8.89183, 0.65, None),  # 20
        (27.0831, 1.9, (1.48749, 70.32)),
        (-18.25921, d22, None),
        (73.43106, 1.2, (1.79504, 28.69)),
        (-179.22763, 0.6, (1.66501, 53.81)),
        (15.48596, d25, None),  # 25
        (17.31291, 3.05, (1.62299, 58.12)),
        (-12.30844, 0.8, (1.834, 37.18)),
        (-65.03803, d28, None),
        (INF, 0.21, (1.5168, 63.88)),
        (INF, 1.348, None),  # 30
        (INF, 0.5, (1.5168, 63.88)),
        (INF, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12061324B2/example-7")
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
