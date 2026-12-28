"""US12791839B2/example-5: camera lens, 6 elements, 26.5 mm, f/3.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 26.5 / 3.3
HALF_FIELD = 39.308

ROWS = [  # radius, thickness, (index, Abbe number)
    (12.769, 0.84, (2.001, 29.1)),  # 1
    (16.333, 1.4, None),
    (INF, 1.52, None),  # 3: stop
    (-13.66, 0.5, (1.69895, 30.1)),
    (15.694, 2.86, (1.7725, 49.6)),  # 5
    (-19.634, 1.31, None),
    (41.421, 4.39, (2.001, 29.1)),
    (-12.109, 0.7, (1.84666, 23.8)),
    (-168.023, 4.77, None),
    (-9.977, 1.7, (1.535, 55.7)),  # 10
    (-17.748, 15.01, None),
]

ASPHERES = {  # surface: K, A4, A6
    10: (0.0, 1.61874e-04, -3.94009e-07),
    11: (0.0, 2.2675e-04, -6.64754e-07),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12791839B2/example-5")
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
