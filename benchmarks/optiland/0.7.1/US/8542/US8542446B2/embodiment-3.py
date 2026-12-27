"""US8542446B2/embodiment-3: zoom lens, 14 elements, 4.45 to 73.303 mm, f/3.44 to 6.16. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 21

POSITIONS = {  # focal length, F-number, half field, d6, d12, d21, d23, d27
    1: (4.4501, 3.44164, 41.5033, 0.3, 18.5099, 3.619, 2.1738, 0.491317),
    2: (18.0934, 4.20219, None, 12.2557, 5.2649, 11.3314, 2.0894, 0.52222),
    3: (73.3027, 6.16157, None, 24.486, 0.3, 12.4827, 8.4551, 0.458123),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -7.1579e-04, 3.34579e-05, -6.64896e-07, 4.88846e-09, 0.0),
    8: (0.0, -9.90606e-04, -3.67284e-06, 1.95498e-06, -6.58573e-08, 0.0),
    13: (0.0, -6.16082e-04, -3.68104e-07, -5.75983e-06, 5.43157e-07, -2.72234e-08),
    14: (0.0, 1.7834e-05, -3.72044e-06, -4.60879e-06, 4.06332e-07, -2.11784e-08),
    24: (0.0, -1.08567e-03, 1.14745e-04, -6.05001e-06, 1.55891e-07, -2.89195e-09),
    25: (0.0, -1.36541e-03, 1.09701e-04, -4.19438e-06, 2.41875e-08, 0.0),
}  # fmt: skip


def rows(d6, d12, d21, d23, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (57.544, 0.75, (1.84666, 23.8)),  # 1
        (32.901, 0.01, (1.56732, 42.8)),
        (32.901, 2.6109, (1.497, 81.6)),
        (-118.2034, 0.15, None),
        (24.2185, 1.5259, (1.72916, 54.7)),  # 5
        (50.9768, d6, None),
        (29.359, 0.5, (1.87702, 37)),
        (5.2996, 4.053, None),
        (-7.8908, 0.3, (1.72916, 54.7)),
        (-60.1367, 0.2368, None),  # 10
        (41.5272, 1.2755, (1.94595, 18)),
        (-26.558, d12, None),
        (6.0696, 2.3711, (1.58332, 59.1)),
        (-23.8815, 0.3189, None),
        (7.1432, 1.3884, (1.497, 81.6)),  # 15
        (109.6119, 0.01, (1.56732, 42.8)),
        (109.6119, 0.3, (1.90366, 31.3)),
        (4.9543, 0.458, None),
        (23.144, 1.098, (1.52996, 55.8)),
        (-12.3013, 0.4, None),  # 20
        (INF, d21, None),  # 21: stop
        (30.2047, 0.5, (1.883, 40.8)),
        (10.2695, d23, None),
        (10.6643, 2.0427, (1.52996, 55.8)),
        (-98.2282, 2.8434, None),  # 25
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8542446B2/embodiment-3")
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
