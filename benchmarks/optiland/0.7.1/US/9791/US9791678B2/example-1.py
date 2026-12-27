"""US9791678B2/example-1: camera lens, 12 elements, 18.5 mm, f/4.11. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11
EPD = 18.5 / 4.11
HALF_FIELD = 39.18

ROWS = [  # radius, thickness, (index, Abbe number)
    (44.9802, 2.0, (1.84666, 23.78)),  # 1
    (30.68, 4.0, (1.755, 52.29)),
    (335.7161, 1.86981, None),
    (46.5048, 1.0, (1.816, 46.63)),
    (9.6609, 3.5, None),  # 5
    (-23.7772, 1.0, (1.816, 46.63)),
    (23.5386, 0.3, None),
    (17.5556, 3.5, (1.85026, 32.35)),
    (-15.6449, 1.0, (1.755, 52.29)),
    (228.0043, 9.61764, None),  # 10
    (INF, 0.528, None),  # 11: stop
    (15.3232, 2.0, (1.5168, 64.12)),
    (1154.3277, 0.066, None),
    (12.4462, 3.0, (1.49782, 82.56)),
    (-21.9705, 1.0, (1.85026, 32.35)),  # 15
    (39.0608, 3.59458, None),
    (-18.6716, 1.6, (1.51823, 58.89)),
    (-12.8073, 0.1, None),
    (12.4847, 2.0, (1.5168, 64.12)),
    (34.3216, 0.7, None),  # 20
    (60.0, 1.0, (1.5168, 64.12)),
    (17.7163, 27.115509, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-0.4197, 6.8136e-05, 2.12992e-06, -3.60026e-08, 8.02177e-10),
    21: (-194.9, -1.53238e-04, -3.21406e-06, 8.44333e-09, 2.91566e-10),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9791678B2/example-1")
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
