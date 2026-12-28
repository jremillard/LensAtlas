"""US12386162B2/example-28: camera lens, 11 elements, 85 mm, f/1.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 85 / 1.83
HALF_FIELD = 14.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (-72.98373, 2.5, (1.6727, 32.2)),  # 1
    (-170.26652, 0.3, None),
    (117.64422, 4.5, (1.94595, 18)),
    (186.71439, 0.436, None),
    (189.1382, 6.0, (1.72916, 54.6)),  # 5
    (-151.29429, 0.1, None),
    (50.47764, 7.0, (1.72916, 54.6)),
    (72.74698, 0.2, None),
    (40.25986, 11.919, (1.59282, 68.7)),
    (-195.06452, 2.5, (1.6727, 32.2)),  # 10
    (26.55143, 6.702, None),
    (INF, 18.306, None),  # 12: stop
    (-29.45199, 1.5, (1.64769, 33.7)),
    (-432.91007, 1.5, None),
    (95.51607, 5.0, (1.77377, 47.2)),  # 15
    (-57.35798, 1.5, None),
    (-90.11025, 4.5, (1.497, 81.6)),
    (-33.31937, 8.127, None),
    (17922.258, 4.0, (1.94595, 18)),
    (-128.51263, 6.878, None),  # 20
    (-63.86657, 2.0, (1.64769, 33.7)),
    (153.63984, 16.721, None),
    (INF, 2.0, (1.5168, 64.1)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, 4.53083e-06, 3.16311e-09, -8.83761e-12, 1.81194e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12386162B2/example-28")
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
# From surface 22, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[21:-1])
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
