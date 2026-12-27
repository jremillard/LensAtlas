"""US11106023B2/example-3: zoom lens, 14 elements, 24.72 to 67.9 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d18, d22, d26, d28
    1: (24.72, 4.0, 43.9, 1.704, 24.986, 4.613, 8.064, 12.846, 0.1),
    2: (46.31, 4.28, None, 15.094, 8.476, 8.792, 3.886, 26.958, 0.099),
    3: (67.9, 4.0, None, 33.353, 2.89, 10.677, 2.0, 33.303, 0.098),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-1.0, 2.00686e-05, 2.9781e-08, 2.98043e-11, 1.72509e-13),
    11: (0.0, -5.31955e-06, 1.45892e-09, 2.19477e-11, -2.48946e-13),
    22: (0.0, 1.44228e-05, -1.30721e-08, 5.35466e-12, -2.19209e-13),
    24: (0.0, 5.35295e-06, 2.8995e-08, -2.95842e-11, 3.7528e-13),
}  # fmt: skip


def rows(d3, d9, d18, d22, d26, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (77.74447, 2.15, (1.84666, 23.8)),  # 1
        (53.55851, 8.02, (1.72916, 54.6)),
        (478.39025, d3, None),
        (1000.0, 2.0, (1.7425, 49.4)),
        (17.13499, 9.008, None),  # 5
        (-103.78967, 1.5, (1.755, 52.3)),
        (80.88445, 0.942, None),
        (41.82797, 3.959, (2.00069, 25.5)),
        (874.65992, d9, None),
        (INF, 1.5, None),  # 10: stop
        (25.63046, 3.669, (1.55332, 71.7)),
        (649.10845, 0.5, None),
        (43.22955, 1.0, (1.83481, 42.7)),
        (18.28418, 4.715, (1.618, 63.3)),
        (-90.2719, 4.286, None),  # 15
        (-32.75074, 1.0, (1.816, 46.6)),
        (18.81533, 5.331, (1.59349, 67)),
        (-22.38426, d18, None),
        (-20.95545, 1.0, (1.8061, 33.3)),
        (-38.43736, 0.45, None),  # 20
        (70.13258, 6.0, (1.62263, 58.2)),
        (-25.2056, d22, None),
        (-28.47777, 3.307, (1.6935, 53.3)),
        (-21.27208, 6.193, None),
        (-24.27627, 1.5, (1.61881, 63.9)),  # 25
        (106.34326, d26, None),
        (INF, 1.6, (1.5168, 64.1)),
        (INF, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11106023B2/example-3")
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
    # From surface 26, the last one with power.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(thickness for _, thickness, _ in table[25:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
