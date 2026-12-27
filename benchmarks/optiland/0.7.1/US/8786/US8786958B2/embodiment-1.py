"""US8786958B2/embodiment-1: zoom lens, 10 elements, 14.49 to 40.529 mm, f/3.64 to 5.82. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d20
    1: (14.49, 3.64041, 41.0208, 17.5987, 1.7513, 5.6647, 14.198694),
    2: (24.2337, 5.61725, None, 6.8877, 6.2454, 6.3373, 14.198045),
    3: (40.5294, 5.82446, None, 0.6, 13.2385, 8.0798, 14.196437),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, 1.14496e-04, -2.63339e-06, -1.86254e-07, 8.36834e-09, -1.39484e-10, 8.35994e-13),
    4: (0.0, 3.22844e-05, -1.61516e-06, -2.58608e-07, 1.09855e-08, -1.82742e-10, 1.12056e-12),
    7: (0.0, -5.65218e-05, 2.07615e-06, -9.76031e-08, 1.35207e-09, 0.0, 0.0),
    8: (0.0, 4.73316e-05, 1.53465e-06, -8.63661e-08, 1.29651e-09, 0.0, 0.0),
    15: (0.0, 1e-04, -3.79078e-07, -2.55568e-07, 7.54488e-09, 0.0, 0.0),
    16: (0.0, 1.18051e-04, 8.72304e-07, -3.47167e-07, 8.65929e-09, 0.0, 0.0),
    17: (0.0, 2.89636e-05, 3.33635e-06, -2.98315e-08, 1.60127e-10, -1.19995e-11, 1.291e-13),
    18: (0.0, -3.29778e-06, 3.33279e-06, -6.91825e-08, 1.49414e-09, -2.5823e-11, 1.63269e-13),
}  # fmt: skip


def rows(d6, d14, d16, d20):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (16.5157, 0.65, (1.91082, 35.2)),  # 1
        (8.511, 5.2588, None),
        (-16.6836, 0.4, (1.5825, 59.4)),
        (-1000.0, 0.2, None),
        (34.4351, 1.2946, (1.94595, 18)),  # 5
        (258.9052, d6, None),
        (11.9534, 2.2379, (1.772, 50)),
        (-77.3543, 1.0, None),
        (INF, 2.1917, None),  # 9: stop
        (79.8159, 0.6364, (1.8061, 33.3)),  # 10
        (7.0348, 2.7867, (1.497, 81.6)),
        (-22.5239, 1.2, None),
        (38.6024, 1.2087, (1.53172, 48.8)),
        (-132.9927, d14, None),
        (-2019.5775, 0.5, (1.854, 40.4)),  # 15
        (13.3591, d16, None),
        (-35.4891, 1.1957, (1.54, 56)),
        (-32.1874, 0.2, None),
        (27.4599, 2.8946, (1.7495, 35)),
        (-1000.0, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8786958B2/embodiment-1")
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
