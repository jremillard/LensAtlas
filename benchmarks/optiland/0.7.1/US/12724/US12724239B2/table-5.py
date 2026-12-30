"""Camera lens, 6 elements, 35.218 mm, f/1.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 26.6028

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    4: (26.869, -7.8085e-05, 8.4246e-09, -4.6595e-09, 1.269e-10, -1.9703e-12, 1.9242e-14, -1.1519e-16, 3.8631e-19, -5.5718e-22),
    5: (-172.849, -0.00010148, 1.1103e-07, 2.2981e-09, -4.833e-11, 6.8518e-13, -6.5998e-15, 3.9143e-17, -1.2737e-19, 1.7238e-22),
    8: (0.568364, 2.0407e-05, 9.987e-07, -4.3079e-08, 1.4568e-09, -3.156e-11, 4.4372e-13, -3.9258e-15, 1.9787e-17, -4.3356e-20),
    9: (0.391365, 1.9163e-05, 2.0382e-07, -4.3174e-09, 9.5681e-11, -1.275e-12, 1.0361e-14, -4.9958e-17, 1.3229e-19, -1.5069e-22),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (35.327, 2.6, 1.9108),  # 1
    (INF, 6.033, 1.9108),  # 2: stop
    (-116.006, 1.623, None),
    (134.942, 5.22, 1.8061),
    (-131.487, 0.19, None),  # 5
    (49.499, 1.5, 1.8467),
    (15.498, 11.925, None),
    (-15.629, 5.578, 1.8061),
    (-16.29, 4.411, None),
    (23.548, 10.009, 1.9108),  # 10
    (234.301, 3.022, None),
    (-37.855, 1.5, 1.62),
    (51.66, 1.823, None),
    (INF, 0.5, 1.4585),
    (INF, 1.280461, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US12724239B2/table-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=15.12)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
