"""US9459433B2/example-4: zoom lens, 16 elements, 40.81 to 147 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d19, d22, d24
    1: (40.81, 2.88, 15.43, 2.56328, 53.22784, 2.5, 17.30858, 3.06837),
    2: (77.27, 2.88, None, 30.41889, 25.3723, 4.62391, 14.85531, 3.39767),
    3: (147.0, 2.88, None, 53.87892, 1.91217, 3.89046, 16.1946, 2.79195),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -3.1251e-06, -3.8756e-10, 5.5927e-11, -1.4099e-13),
    14: (0.0, 1.0047e-05, -3.039e-10, 5.4533e-11, -1.3296e-13),
    22: (-0.0326, -2.5854e-06, 2.4119e-09, -7.1028e-11, 1.4991e-13),
    25: (-0.7171, 7.9298e-07, -2.8322e-09, 2.5344e-12, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d22, d24):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (137.0268, 2.6, (1.7847, 26.29)),  # 1
        (86.6508, 7.76, (1.497, 81.61)),
        (-321.6069, 0.15, None),
        (96.8154, 5.26, (1.43875, 94.93)),
        (624.2467, d5, None),  # 5
        (-227.2066, 3.37, (1.8081, 22.76)),
        (-59.4074, 1.6, (1.48749, 70.23)),
        (30.8341, 2.75, (1.8, 29.84)),
        (39.2048, 4.99, None),
        (-49.6375, 1.5, (1.83481, 42.73)),  # 10
        (458.1191, d11, None),
        (INF, 1.8, None),  # 12: stop
        (39.4392, 5.76, (1.497, 81.61)),
        (-87.6954, 7.98, None),
        (70.3121, 1.5, (1.84666, 23.78)),  # 15
        (32.8253, 6.58, (1.59282, 68.63)),
        (-51.5148, 0.15, None),
        (129.4168, 3.1, (1.497, 81.61)),
        (-94.067, d19, None),
        (789.7458, 2.0, (1.92286, 18.9)),  # 20
        (-86.5458, 1.0, (1.7432, 49.29)),
        (21.6608, d22, None),
        (-356.0768, 1.0, (1.62004, 36.26)),
        (28.8, d24, None),
        (31.6086, 9.58, (1.8061, 40.88)),  # 25
        (-24.0, 1.3, (1.64769, 33.79)),
        (INF, 26.0632, None),
        (INF, 4.0, (1.51633, 64.14)),
        (INF, 0.8, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9459433B2/example-4")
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
    # From surface 26, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[25:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
