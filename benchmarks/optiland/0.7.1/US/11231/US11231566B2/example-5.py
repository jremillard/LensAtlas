"""US11231566B2/example-5: zoom lens, 12 elements, 24.72 to 67.9 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d19, d23, d25
    1: (24.72, 4.0, 43.3, 2.0, 23.685, 8.059, 18.482, 0.101),
    2: (46.31, 4.0, None, 23.094, 7.628, 3.733, 34.186, 0.101),
    3: (67.9, 4.0, None, 37.212, 1.0, 1.0, 46.595, 0.102),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-1.0, 1.27904e-05, 4.25474e-08, -1.06207e-10, 3.28727e-13),
    11: (0.0, -2.37429e-05, -4.66597e-09, -4.37585e-10, 2.03678e-12),
    18: (0.0, -1.38634e-05, 3.10542e-08, -4.01477e-11, 9.0145e-14),
    22: (0.0, -4.0448e-06, -1.42432e-08, 1.81173e-10, -7.62702e-13),
}  # fmt: skip


def rows(d3, d9, d19, d23, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (119.326, 2.15, (1.84666, 23.8)),  # 1
        (68.71728, 8.6, (1.755, 52.3)),
        (-1041.5639, d3, None),
        (-457.171, 2.0, (1.85135, 40.1)),
        (20.61283, 7.414, None),  # 5
        (-71.55363, 1.5, (1.49782, 82.6)),
        (108.27671, 0.1, None),
        (42.73022, 4.055, (2.00069, 25.5)),
        (567.23839, d9, None),
        (INF, 1.5, None),  # 10: stop
        (49.74902, 2.954, (1.55332, 71.7)),
        (-831.6807, 5.492, None),
        (119.77899, 3.0, (1.86074, 23.1)),
        (-32.91562, 0.1, None),
        (788.35305, 4.307, (1.49782, 82.6)),  # 15
        (-22.05418, 1.5, (1.86074, 23.1)),
        (30.0, 3.522, None),
        (41.01853, 7.0, (1.59201, 67)),
        (-22.23377, d19, None),
        (1063.6453, 2.804, (1.902, 25.3)),  # 20
        (-64.43734, 3.021, None),
        (-73.11499, 1.5, (1.80139, 45.5)),
        (30.5344, d23, None),
        (INF, 1.5, (1.5168, 64.1)),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11231566B2/example-5")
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
    # From surface 23, the last one with power.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(thickness for _, thickness, _ in table[22:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
