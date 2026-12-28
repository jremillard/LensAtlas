"""US9904044B2/embodiment-4: zoom lens, 14 elements, 16.5 to 50 mm, f/3.26 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d6, d9, d11, d17, d19, d25
    1: (16.5, 3.26, 41.89, 36.41, 1.49, 1.96, 11.55, 0.99, 49.438581),
    2: (35.0, 3.58, 22.92, 8.5, 7.21, 24.15, 8.42, 4.13, 49.448716),
    3: (50.0, 4.0, 16.49, 4.13, 1.5, 34.23, 4.61, 7.93, 49.452969),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (2.99107, 7.33965e-06, -4.16481e-09, 6.68382e-12, -5.59885e-15, 2.9087e-18),
    10: (0.0, -4.67248e-06, 4.6501e-09, -4.88533e-11, 1.99102e-13, -3.03795e-16),
    18: (0.0, 1.67124e-06, 7.12145e-09, -7.61635e-11, 9.72722e-13, -4.78927e-15),
}  # fmt: skip


def rows(d6, d9, d11, d17, d19, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (158.682, 2.7, (1.48749, 70.23)),  # 1
        (21.477, 23.52, None),
        (-65.332, 1.5, (1.729157, 54.68)),
        (116.976, 3.57, None),
        (111.421, 5.23, (1.696797, 55.53)),  # 5
        (-332.807, d6, None),
        (67.228, 6.45, (1.618, 63.33)),
        (-38.833, 1.35, (1.8, 29.84)),
        (-121.222, d9, None),
        (68.223, 5.44, (1.496999, 81.54)),  # 10
        (-49.716, d11, None),
        (INF, 1.67, None),  # 12: stop
        (-80.222, 0.8, (1.729157, 54.68)),
        (19.087, 2.46, (1.808095, 22.76)),
        (120.749, 4.52, None),  # 15
        (-26.029, 0.8, (1.804, 46.58)),
        (403.345, d17, None),
        (82.237, 6.17, (1.496999, 81.54)),
        (-25.255, d19, None),
        (550.937, 5.26, (1.59522, 67.74)),  # 20
        (-22.821, 0.9, (1.95375, 32.32)),
        (-45.694, 0.38, None),
        (70.482, 5.99, (1.496999, 81.54)),
        (-25.12, 0.9, (1.882997, 40.76)),
        (-69.445, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9904044B2/embodiment-4")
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
