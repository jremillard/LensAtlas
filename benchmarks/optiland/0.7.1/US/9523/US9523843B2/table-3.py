"""US9523843B2/table-3: zoom lens, 20 elements, 18.556 to 291.576 mm, f/3.63 to 5.88. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d15, d23, d28, d35
    1: (18.55566, 3.63338, 38.94112, 2.127, 34.0778, 3.362, 9.4601, 39.171624),
    2: (103.95947, 5.6273, None, 55.3228, 11.3547, 10.6767, 2.1455, 70.496506),
    3: (291.57591, 5.88308, None, 79.772, 2.0, 11.8221, 1.0, 82.476743),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 4.16398e-06, -7.55222e-09, -2.91689e-12, 5.62106e-14),
    24: (0.0, 3.83569e-06, -1.03578e-09, 0.0, 0.0),
    29: (0.0, -1.60868e-05, 8.1636e-09, -3.5502e-11, 7.60058e-14),
}  # fmt: skip


def rows(d5, d15, d23, d28, d35):
    """Surfaces 1 to 35: radius, thickness, (index, Abbe number)."""
    return [
        (193.3806, 2.0, (1.883, 40.77)),  # 1
        (66.8356, 9.2308, (1.437, 95)),
        (-341.1492, 0.1, None),
        (68.7895, 6.9876, (1.603, 65.47)),
        (-2649.8932, d5, None),  # 5
        (84.7687, 0.15, (1.55389, 38.09)),
        (73.9375, 1.2, (1.83481, 42.72)),
        (16.9482, 6.4297, None),
        (-53.1785, 1.0, (1.816, 46.63)),
        (46.7094, 0.15, None),  # 10
        (30.6392, 5.3788, (1.76182, 26.56)),
        (-48.9688, 1.3969, None),
        (-24.4225, 1.0, (1.816, 46.63)),
        (69.1045, 2.5238, (1.80809, 22.79)),
        (-121.9436, d15, None),  # 15
        (INF, 1.0, None),  # 16: stop
        (66.0818, 3.4359, (1.59282, 68.69)),
        (-50.3712, 0.1, None),
        (59.4265, 2.7806, (1.48749, 70.45)),
        (-108.4787, 0.1, None),  # 20
        (49.6794, 4.1166, (1.48749, 70.45)),
        (-33.8364, 1.0, (1.80809, 22.79)),
        (-167.679, d23, None),
        (-64.8924, 1.0, (1.6935, 53.22)),
        (27.124, 2.1444, (1.76182, 26.56)),  # 25
        (65.8441, 4.7317, None),
        (-25.1485, 1.0, (1.72916, 54.66)),
        (-73.7286, d28, None),
        (-448.3142, 3.9005, (1.58913, 61.18)),
        (-23.6418, 0.1, None),  # 30
        (37.4375, 4.9809, (1.48749, 70.45)),
        (-44.9641, 1.7325, None),
        (-102.6299, 1.0, (1.883, 40.77)),
        (23.1773, 4.5117, (1.54814, 45.79)),
        (-619.0262, d35, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9523843B2/table-3")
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
