"""US12724252B2/example-1: wide-angle lens, 8 elements, 18.4 mm, f/5.72. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 18.4 / 5.72
HALF_FIELD = 50.09

ROWS = [  # radius, thickness, (index, Abbe number)
    (-357.725, 1.2, (1.69343, 53.3)),  # 1
    (6.954, 2.756, None),
    (12.294, 2.3, (1.90043, 37.38)),
    (28.572, 8.153, None),
    (INF, 1.0, None),  # 5
    (INF, 0.7, None),  # 6: stop
    (7.133, 2.598, (1.497, 81.61)),
    (-41.896, 0.221, None),
    (12.222, 1.449, (1.5311, 55.91)),
    (12.544, 0.852, None),  # 10
    (-32.13, 2.22, (1.497, 81.61)),
    (-6.73, 0.9, (1.860999, 37.1)),
    (-21.076, 7.266, None),
    (-10.583, 1.2, (1.88202, 37.23)),
    (-14.489, 5.0, None),  # 15
    (111.344, 3.056, (1.95375, 32.33)),
    (-162.063, 8.587137, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.0, 1.5424e-06, -8.3988e-08, -3.0649e-10, 4.4239e-12),
    2: (-0.364, -6.44e-05, -8.2111e-07, -7.4721e-09, -4.0071e-10),
    9: (0.0, -1.7502e-04, -4.9201e-07, 5.436e-07, -4.5297e-11),
    10: (0.0, -2.7091e-04, 3.989e-08, 4.1729e-07, 4.0626e-08),
    13: (0.0, 4.6801e-04, 1.0244e-05, 1.2203e-07, -1.5857e-10),
    14: (-0.014, 3.5436e-04, -2.4094e-06, 7.1549e-09, -6.6462e-11),
    15: (-0.146, 3.225e-04, -1.9429e-06, 7.6924e-10, 1.5871e-11),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12724252B2/example-1")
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
