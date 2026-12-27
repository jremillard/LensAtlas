"""US8537249B2/embodiment-12: camera lens, 14 elements, 41.2 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 41.2 / 4.12
HALF_FIELD = 15.1834

ROWS = [  # radius, thickness, (index, Abbe number)
    (68.1363, 4.5747, (1.48749, 70.4)),  # 1
    (-287.823, 0.15, None),
    (42.4643, 1.0, (1.85026, 32.3)),
    (29.1741, 5.0, (1.497, 81.6)),
    (89.6129, 1.2958, None),  # 5
    (-1358.6494, 0.8, (1.8061, 33.3)),
    (12.9241, 2.2827, (1.94595, 18)),
    (26.685, 1.4468, None),
    (-33.8094, 0.7, (1.8042, 46.5)),
    (144.8514, 19.3261, None),  # 10
    (17.6399, 3.9021, (1.73077, 40.5)),
    (1055.632, 1.5001, None),
    (INF, 1.5001, None),  # 13: stop
    (32.0323, 0.8, (1.90366, 31.3)),
    (11.6011, 3.1608, (1.48749, 70.4)),  # 15
    (27.4878, 1.6, None),
    (19.6508, 4.9794, (1.58913, 61.3)),
    (-18.4676, 0.7, (1.76182, 26.6)),
    (-29.1313, 2.6, None),
    (41.2887, 0.7, (1.7725, 49.6)),  # 20
    (17.0814, 22.0703, None),
    (-23.6745, 0.8, (1.8042, 46.5)),
    (220.8226, 1.5, None),
    (46.8017, 3.5601, (1.84666, 23.8)),
    (-70.7377, 15.049438, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -2.47062e-05, -1.8289e-07, -7.93195e-10, -4.5744e-11),
    12: (0.0, -8.641e-06, -5.26895e-08, -5.1272e-09, -8.0474e-12),
    17: (0.0, -3.42952e-05, 1.68516e-07, -5.58098e-09, 5.7277e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8537249B2/embodiment-12")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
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
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
