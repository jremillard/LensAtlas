"""US7974012B2/example-5: zoom lens, 18 elements, 16.4 to 102 mm, f/3.6 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d5, d14, d20, d26, d31
    1: (16.4, 3.6, 42.0, 1.709, 18.207, 2.525, 4.0, 38.199485),
    2: (55.0, 5.1, None, 26.331, 4.749, 5.05, 1.475, 62.874129),
    3: (102.0, 5.8, None, 37.251, 0.2, 5.525, 1.0, 78.617375),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-158.1928, 4.5259e-05, -2.0803e-07, 7.0439e-10, -1.27e-12),
    21: (8.3216, 3.1116e-05, 3.2673e-08, 0.0, 0.0),
    31: (-2.2227, 1.3853e-05, 6.33e-09, -1.4184e-10, 1.5652e-13),
}  # fmt: skip


def rows(d5, d14, d20, d26, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (153.8859, 1.8, (1.84666, 23.78)),  # 1
        (57.0964, 7.087, (1.630009, 61.28)),
        (3646.5256, 0.1, None),
        (48.8123, 4.415, (1.81547, 46.65)),
        (138.1872, d5, None),  # 5
        (99.0907, 0.2, (1.55389, 38.09)),
        (69.8084, 1.0, (1.825495, 44.24)),
        (11.3523, 6.3636, None),
        (-26.7608, 1.0, (1.834, 42.6)),
        (37.866, 0.5309, None),  # 10
        (29.7415, 5.0776, (1.848386, 22.93)),
        (-24.9665, 0.8398, None),
        (-20.4861, 1.0028, (1.832305, 37.93)),
        (-62.1035, d14, None),
        (INF, 1.1, None),  # 15: stop
        (28.8737, 1.75, (1.84666, 23.78)),
        (17.205, 4.1402, (1.519, 59.42)),
        (-28.5208, 0.2, None),
        (22.7031, 2.351, (1.498, 82.49)),
        (150.0469, d20, None),  # 20
        (-41.4874, 0.15, (1.55389, 38.09)),
        (-36.4874, 1.0, (1.834, 37.16)),
        (15.4285, 3.0254, (1.805181, 25.43)),
        (480.3477, 4.5, None),
        (-19.6899, 1.0, (1.820865, 40.29)),  # 25
        (-51.7953, d26, None),
        (39.2092, 5.9232, (1.494313, 69.65)),
        (-19.8633, 0.6672, None),
        (41.5729, 7.0735, (1.48749, 70.41)),
        (-15.2714, 1.4, (1.8061, 40.78)),  # 30
        (-67.991, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7974012B2/example-5")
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
