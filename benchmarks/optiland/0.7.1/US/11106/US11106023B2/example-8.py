"""US11106023B2/example-8: zoom lens, 14 elements, 24.72 to 67.89 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d18, d22, d25, d27
    1: (24.72, 4.0, 44.9, 2.0, 20.989, 4.914, 5.044, 12.462, 0.1),
    2: (46.31, 4.0, None, 19.945, 5.771, 2.181, 4.055, 26.394, 0.1),
    3: (67.89, 4.0, None, 36.744, 1.0, 2.103, 1.0, 37.651, 0.101),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-1.0, 1.29856e-05, 3.72807e-08, -9.91643e-11, 5.62653e-13),
    11: (0.0, -6.13337e-06, 1.52342e-08, -1.33494e-10, 5.0728e-13),
    21: (0.0, -1.56957e-05, -4.44053e-08, -8.01823e-10, -6.52474e-14),
    22: (0.0, 6.23173e-06, -4.75716e-08, -5.19265e-10, -1.02402e-13),
    25: (0.0, 1.2549e-06, 3.0076e-08, -1.22687e-10, 3.40306e-13),
}  # fmt: skip


def rows(d3, d9, d18, d22, d25, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (116.51174, 2.15, (1.84666, 23.8)),  # 1
        (68.14169, 8.5, (1.755, 52.3)),
        (-1607.2165, d3, None),
        (643.64333, 2.0, (1.85135, 40.1)),
        (22.47852, 12.291, None),  # 5
        (-49.00635, 1.5, (1.49782, 82.6)),
        (35.41428, 0.1, None),
        (32.93414, 4.0, (2.00069, 25.5)),
        (134.12564, d9, None),
        (INF, 1.5, None),  # 10: stop
        (23.68026, 5.0, (1.55332, 71.7)),
        (-51.23473, 1.136, None),
        (87.42815, 1.0, (1.97484, 25.9)),
        (48.006, 5.0, (1.618, 63.3)),
        (-93.41134, 1.653, None),  # 15
        (-27.67767, 4.5, (1.618, 63.3)),
        (-14.25207, 1.0, (1.63137, 35.1)),
        (3549.6296, d18, None),
        (34.01132, 1.5, (1.83858, 33.3)),
        (52.01107, 6.5, None),  # 20
        (505.5544, 4.0, (1.59201, 67)),
        (-61.72425, d22, None),
        (106.95458, 10.0, (1.5168, 64.1)),
        (-20.0, 1.5, (1.7433, 49.3)),
        (144.5068, d25, None),  # 25
        (INF, 1.5, (1.5168, 64.1)),
        (INF, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11106023B2/example-8")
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
    # From surface 25, the last one with power.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(thickness for _, thickness, _ in table[24:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
