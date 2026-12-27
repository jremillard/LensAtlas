"""US8537268B2/embodiment-10: zoom lens, 10 elements, 5.269 to 12.372 mm, f/2.07 to 2.86. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d4, d8, d15, d17, d19
    1: (5.2695, 2.06994, 45.6513, 20.6195, 4.7442, 4.2983, 3.6306, 0.882957),
    2: (8.0435, 2.39281, None, 9.0131, 4.1037, 5.6196, 5.1036, 0.877732),
    3: (12.372, 2.86402, None, 1.5, 3.0, 7.3944, 7.7983, 0.87956),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.31819, 2.4042e-04, 2.98275e-07, 2.67594e-09, 1.34408e-11, -2.46367e-20),
    5: (3.19653, -2.55826e-04, -7.46403e-06, 1.55843e-07, -9.75799e-09, 7.77587e-20),
    10: (-0.33776, -1.98834e-04, 2.3015e-06, -1.86669e-07, 4.76364e-09, 0.0),
    17: (0.0, 3.17013e-06, 4.73217e-06, -8.64215e-07, 5.82238e-08, -1.4695e-09),
}  # fmt: skip


def rows(d4, d8, d15, d17, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (66.278, 2.4, (1.8047, 41)),  # 1
        (7.494, 4.524, None),
        (12.809, 2.148, (1.94595, 18)),
        (17.575, d4, None),
        (12.017, 1.75, (1.80359, 40.8)),  # 5
        (863.369, 0.005, (1.56732, 42.8)),
        (863.369, 0.5, (1.8061, 33.3)),
        (14.633, d8, None),
        (INF, 0.3, None),  # 9: stop
        (10.721, 3.0, (1.68863, 52.8)),  # 10
        (-29.134, 0.303, None),
        (13.135, 2.057, (1.83481, 42.7)),
        (-15.287, 0.005, (1.56732, 42.8)),
        (-15.287, 0.658, (1.7552, 27.5)),
        (5.966, d15, None),  # 15
        (16.547, 2.5, (1.60602, 57.4)),
        (-73.927, d17, None),
        (INF, 0.9, (1.5168, 64.2)),
        (INF, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8537268B2/embodiment-10")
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
