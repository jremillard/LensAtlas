"""US8611019B2/embodiment-2: zoom lens, 9 elements, 14.49 to 40.53 mm, f/3.64 to 5.82. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15, d17
    1: (14.4901, 3.64081, 40.5875, 17.8921, 1.9455, 5.0392, 14.198367),
    2: (24.2339, 5.30486, None, 6.8972, 8.0042, 5.1016, 14.197927),
    3: (40.5297, 5.82465, None, 0.6, 17.2454, 7.0316, 14.19646),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.16616e-04, -1.38234e-06, 4.73937e-09, -3.50222e-12),
    2: (0.0, -4.22393e-05, 1.37632e-06, -2.56086e-08, -5.90837e-11),
    3: (0.0, -2.71218e-04, 1.46041e-06, 0.0, 0.0),
    4: (0.0, -2.53967e-04, 1.04442e-06, 0.0, 0.0),
    5: (0.0, -6.10941e-05, -5.00881e-08, 0.0, 0.0),
    6: (0.0, 8.03906e-05, -3.33192e-07, 1.47634e-08, -2.38817e-10),
    11: (0.0, -1.28225e-05, -7.75636e-07, 1.1604e-07, -3.38437e-09),
    14: (0.0, -2.06078e-04, 1.24914e-07, 0.0, 0.0),
    15: (0.0, -1.99722e-04, 1.55812e-07, 0.0, 0.0),
    16: (0.0, -2.26025e-05, 1.79648e-07, -1.0613e-09, 3.25934e-12),
    17: (0.0, -3.48646e-05, 1.34307e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (-1182.9918, 0.8, (1.772, 50)),  # 1
        (9.8626, 3.7899, None),
        (15.5744, 1.7426, (2.0017, 20.6)),
        (23.531, d4, None),
        (10.9717, 2.3347, (1.69385, 53.1)),  # 5
        (-46.7463, 1.3858, None),
        (INF, 2.0, None),  # 7: stop
        (80.7697, 0.4, (1.85026, 32.3)),
        (6.7699, 2.7255, (1.497, 81.6)),
        (-14.4416, 0.5, None),  # 10
        (-55.0692, 1.1761, (1.81, 41)),
        (-22.162, 0.3, (1.48749, 70.4)),
        (44.2894, d13, None),
        (1000.0, 0.6, (1.772, 50)),
        (15.3876, d15, None),  # 15
        (39.2079, 3.7385, (1.854, 40.4)),
        (-46.8985, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8611019B2/embodiment-2")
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
