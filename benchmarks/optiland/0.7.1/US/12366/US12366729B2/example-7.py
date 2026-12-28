"""US12366729B2/example-7: telephoto lens, 17 elements, 390 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18
EPD = 390 / 2.9
HALF_FIELD = 3.14795

ROWS = [  # radius, thickness, (index, Abbe number)
    (439.8093, 8.2, (1.5186, 69.89)),  # 1
    (-1741.2521, 0.1, None),
    (222.5379, 12.0, (1.433852, 95.25)),
    (1393.9654, 97.1809, None),
    (139.4073, 11.0, (1.433852, 95.25)),  # 5
    (-380.4635, 0.105, None),
    (-416.7878, 3.0, (1.68376, 37.64)),
    (192.2903, 59.0562, None),
    (102.4273, 6.6, (1.66382, 27.35)),
    (-401.4769, 0.1362, None),  # 10
    (-360.0793, 1.8, (1.737999, 32.26)),
    (58.7393, 8.8, (1.49782, 82.57)),
    (1167.4655, 16.0689, None),
    (83.8395, 6.2, (1.49782, 82.57)),
    (10090.064, 4.1, None),  # 15
    (690.6259, 1.8, (1.755, 52.33)),
    (60.0805, 14.2286, None),
    (INF, 7.0861, None),  # 18: stop
    (-246.8276, 1.8, (1.910822, 35.25)),
    (116.7166, 3.8112, None),  # 20
    (-73.3878, 4.1, (1.846663, 23.78)),
    (-39.7299, 1.8, (1.49782, 82.57)),
    (433.0885, 4.6, None),
    (89.2307, 3.8, (1.61266, 44.46)),
    (-1734.6597, 40.2586, None),  # 25
    (55.6338, 5.5, (1.6968, 55.52)),
    (-779.8112, 10.0, None),
    (INF, 1.5, (1.5168, 63.88)),
    (INF, 0.1, None),
    (63.5589, 1.5, (1.804, 46.6)),  # 30
    (26.0339, 8.8, (1.61266, 44.46)),
    (-212.3772, 4.7866, None),
    (-69.8293, 1.5, (2.000694, 25.46)),
    (198.2621, 54.0003, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12366729B2/example-7")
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
