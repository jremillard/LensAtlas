"""US12366729B2/example-1: telephoto lens, 19 elements, 392.005 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18
EPD = 392.005 / 2.9
HALF_FIELD = 3.13375

ROWS = [  # radius, thickness, (index, Abbe number)
    (500.0, 7.0, (1.5186, 69.89)),  # 1
    (50155.639, 0.3, None),
    (172.1985, 12.0, (1.433852, 95.25)),
    (559.2575, 119.077, None),
    (141.8474, 11.5, (1.433852, 95.25)),  # 5
    (-457.997, 2.1814, None),
    (-638.2538, 3.0, (1.68376, 37.64)),
    (269.5417, 21.6254, None),
    (103.5879, 8.0, (1.66382, 27.35)),
    (-5000.0, 1.5, None),  # 10
    (-571.5429, 3.0, (1.738, 32.26)),
    (65.7381, 7.0, (1.49782, 82.57)),
    (240.393, 19.5899, None),
    (76.6984, 7.25, (1.59349, 66.99)),
    (479.2851, 5.8959, None),  # 15
    (357.8302, 4.0, (1.95375, 32.33)),
    (45.0894, 7.5433, None),
    (INF, 4.3913, None),  # 18: stop
    (-147.6061, 5.2382, (1.902, 25.26)),
    (-41.5553, 1.7, (1.7432, 49.26)),  # 20
    (336.5036, 2.0, None),
    (152.7003, 3.388, (1.755, 52.34)),
    (-1098.657, 0.3, None),
    (146.5231, 5.5, (1.64, 60.2)),
    (-105.8853, 1.5, (1.84666, 23.8)),  # 25
    (-264.8737, 2.0, None),
    (-269.8582, 1.7, (1.64, 60.2)),
    (199.0203, 43.8825, None),
    (INF, 1.5, (1.5168, 64.14)),
    (INF, 4.0, None),  # 30
    (140.9036, 11.8663, (1.78472, 25.64)),
    (-46.3311, 1.7, (1.94595, 17.98)),
    (-101.645, 1.2, None),
    (-391.2744, 4.193, (1.79504, 28.69)),
    (-97.7638, 15.2778, None),  # 35
    (-71.8729, 1.7, (2.001, 29.12)),
    (600.0, 54.5016, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12366729B2/example-1")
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
