"""US8503090B2/example-1: zoom lens, 7 elements, 3.12 to 7.74 mm, f/2.81 to 4.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4

POSITIONS = {  # focal length, F-number, half field, object distance, d3, d11
    1: (3.12, 2.81, 37.665, INF, 2.83, 0.48),
    2: (3.4, 2.98, 34.16, 99.84, 2.6, 0.72),
    3: (7.96, 4.97, 15.925, INF, 0.2, 3.12),
    4: (7.74, 4.92, 16.37, 543.6, 0.3, 3.01),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.0, -3.27261e-02, 7.5929e-03, -4.42538e-04, -6.8451e-05),
    3: (-1.0, -4.0332e-02, 1.1049e-02, -3.3601e-04, -3.2602e-04),
    5: (0.0, -2.68318e-02, -2.49567e-02, 7.31686e-03, -1.52062e-02),
    6: (0.0, -4.27094e-02, -2.02273e-02, 1.03398e-03, -7.25287e-03),
    9: (0.0, 7.35129e-02, 8.47754e-04, 7.68574e-02, 0.0),
    10: (0.0, -1.44219e-01, 8.68545e-03, 1.08777e-01, -1.083e-01),
    11: (-1.0, -6.9929e-02, 8.61586e-02, -1.22815e-02, -6.7305e-03),
    12: (0.0, -2.97803e-02, 9.93186e-03, -1.40598e-03, -4.49689e-07),
    13: (-0.491, 5.60354e-03, 1.33571e-03, 3.98382e-04, -7.33348e-05),
}  # fmt: skip


def rows(d3, d11):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (284.077, 0.3, (1.6935, 53.2)),  # 1
        (3.822, 0.28, (1.63387, 23.38)),
        (3.814, d3, None),
        (INF, 0.0, None),  # 4: stop
        (2.077, 0.76, (1.59201, 67.02)),  # 5
        (-24.1, 0.1, None),
        (2.224, 0.56, (1.834, 37.16)),
        (-9.331, 0.21, (1.61, 25.6)),
        (1.619, 0.78, None),
        (-2.35, 0.27, (1.54454, 55.9)),  # 10
        (-17868.043, d11, None),
        (-5.803, 1.42, (1.54454, 55.9)),
        (-1.777, 0.3, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.3, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle, distance=INF):
    lens = Optic("US8503090B2/example-1")
    lens.surfaces.add(index=0, thickness=distance)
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
for position, (focal, f_number, angle, distance, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle, distance=distance)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 13, the last one with power.
    out[f"bf_{position}"] = paraxial_focus(build(table, focal / f_number, 0.0)) + (
        sum(thickness for _, thickness, _ in table[12:-1])
    )
    # The half field is the angle of the chief ray. The same ray is traced with the object at
    # infinity. A close object point would be placed with the paraxial entrance pupil, and its
    # chief ray has another angle.
    out[f"ih_{position}"] = chief_ray_height(build(table, focal / f_number, angle))
print(json.dumps(out))
