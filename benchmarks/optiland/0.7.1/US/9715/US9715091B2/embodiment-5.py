"""US9715091B2/embodiment-5: zoom lens, 26 elements, 8.8 to 1188 mm, f/1.8 to 6.16. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 27

POSITIONS = {  # focal length, F-number, half field, d10, d17, d24, d26, d51
    1: (8.8, 1.8, 32.01, 2.64, 287.03, 1.02, 3.0, 12.031227),
    2: (85.0, 1.8, 3.7, 148.46, 114.22, 6.34, 24.67, 12.031286),
    3: (1188.0, 6.16, 0.27, 194.5, 1.99, 36.45, 60.75, 12.144995),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-4155620.0, 1.29729e-06, -1.70902e-10, 4.37596e-13, 2.88303e-17),
    19: (-11.7434, -8.13611e-08, 2.781e-11, 2.24605e-14, -8.30743e-18),
    25: (1.38954, -2.04062e-08, -1.14741e-10, 1.15408e-13, -4.62148e-17),
}  # fmt: skip


def rows(d10, d17, d24, d26, d51):
    """Surfaces 1 to 51: radius, thickness, (index, Abbe number)."""
    return [
        (1300.941, 6.0, (1.834, 37.2)),  # 1
        (291.045, 2.42, None),
        (297.351, 27.47, (1.43387, 95.1)),
        (-916.326, 26.45, None),
        (304.176, 19.64, (1.43387, 95.1)),  # 5
        (-64063.025, 0.25, None),
        (256.19, 20.1, (1.43387, 95.1)),
        (2748.569, 1.2, None),
        (215.536, 14.0, (1.43875, 94.9)),
        (463.858, d10, None),  # 10
        (16820.626, 2.2, (2.0033, 28.3)),
        (103.687, 7.07, None),
        (-112.525, 1.4, (1.883, 40.8)),
        (44.393, 9.02, (1.95906, 17.5)),
        (-227.604, 3.63, None),  # 15
        (-63.966, 1.6, (1.883, 40.8)),
        (84.986, d17, None),
        (146.306, 11.55, (1.55332, 71.7)),
        (-162.83, 0.5, None),
        (120.278, 10.56, (1.59282, 68.6)),  # 20
        (-465.328, 0.2, None),
        (113.681, 2.5, (1.84666, 23.8)),
        (54.34, 15.45, (1.43875, 94.9)),
        (-93823.566, d24, None),
        (159.441, 8.49, (1.59551, 39.2)),  # 25
        (7631.673, d26, None),
        (INF, 3.81, None),  # 27: stop
        (-65.634, 1.4, (1.816, 46.6)),
        (38.49, 0.2, None),
        (36.274, 6.01, (1.80809, 22.8)),  # 30
        (-550.522, 4.81, None),
        (-101.638, 1.4, (1.883, 40.8)),
        (-478.263, 1.99, None),
        (-173.501, 1.8, (1.755, 52.3)),
        (110.372, 2.83, (1.84666, 23.8)),  # 35
        (204.004, 3.03, None),
        (INF, 13.39, (1.62041, 60.3)),
        (90.49, 5.92, None),
        (-989.776, 5.43, (1.48749, 70.2)),
        (-40.759, 0.2, None),  # 40
        (-125.869, 1.6, (1.883, 40.8)),
        (41.43, 9.89, (1.497, 81.5)),
        (-34.517, 0.2, None),
        (88.728, 10.84, (1.56732, 42.8)),
        (-30.08, 1.6, (1.883, 40.8)),  # 45
        (-1248.023, 0.2, None),
        (81.277, 8.44, (1.48749, 70.2)),
        (-38.832, 14.0, None),
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.51633, 64.2)),  # 50
        (INF, d51, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9715091B2/embodiment-5")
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
