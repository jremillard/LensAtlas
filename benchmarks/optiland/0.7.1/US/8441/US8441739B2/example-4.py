"""US8441739B2/example-4: camera lens, 20 elements, 71.23 mm, f/4.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 20
EPD = 71.23 / 4.25
HALF_FIELD = 17.157

ROWS = [  # radius, thickness, (index, Abbe number)
    (105.5853, 2.5, (1.83079, 33.24)),  # 1
    (61.8846, 8.8, (1.49782, 82.52)),
    (-2502.4443, 0.1, None),
    (61.0485, 8.5, (1.49782, 82.52)),
    (3247.119, 1.5, None),  # 5
    (1271.6072, 2.0, (1.81226, 39.72)),
    (32.2961, 6.622, None),
    (-72.5848, 1.8, (1.487588, 70.5)),
    (36.7994, 5.0132, (1.846586, 23.78)),
    (-408.4276, 2.4231, None),  # 10
    (-51.3707, 1.8, (1.729273, 54.64)),
    (460.3188, 22.173, None),
    (133.8896, 3.2225, (1.729405, 54.63)),
    (-138.3727, 0.1, None),
    (123.336, 2.0, (1.834, 37.16)),  # 15
    (39.9361, 5.9, (1.603001, 65.46)),
    (-99.243, 13.158, None),
    (-50.0, 2.0, (1.755199, 27.51)),
    (-69.2551, 17.641, None),
    (INF, 0.1, None),  # 20: stop
    (53.4321, 3.7929, (1.716315, 55.44)),
    (-237.0413, 0.1, None),
    (41.6389, 4.0, (1.49782, 82.52)),
    (-6903.8689, 2.0, (1.849124, 31.49)),
    (44.4196, 16.778, None),  # 25
    (INF, 2.0, None),
    (71.7392, 3.4, (1.80809, 22.79)),
    (-105.2565, 1.6, (1.692515, 55.47)),
    (34.4941, 2.6264, None),
    (-771.7031, 1.6, (1.840743, 30.47)),  # 30
    (64.2379, 1.5, None),
    (INF, 1.5, None),
    (47.779, 4.1209, (1.51429, 65.99)),
    (-96.182, 0.1, None),
    (62.0757, 3.9, (1.504175, 66.58)),  # 35
    (-311.1825, 4.4088, None),
    (-33.3826, 1.9, (1.800999, 34.96)),
    (-53.0369, 51.785283, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8441739B2/example-4")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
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
