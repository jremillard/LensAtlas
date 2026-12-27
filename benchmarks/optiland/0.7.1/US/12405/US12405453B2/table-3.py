"""US12405453B2/table-3: 25-element 1000 mm f/8 telephoto lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618

ROWS = [  # radius, thickness, (index, Abbe number)
    (239.922, 10.06, (1.59349, 67)),
    (7630.475, 143.66, None),
    (92.483, 11.58, (1.43387, 95.1)),
    (-609.787, 0.07, None),
    (-571.874, 1.85, (1.8061, 33.3)),
    (110.755, 0.15, None),
    (80.471, 8, (1.43387, 95.1)),
    (268.516, 29.41, None),
    (74.041, 3.77, (1.92286, 18.9)),
    (114.095, 0.15, None),
    (81.951, 2.1, (1.83481, 42.7)),
    (40.678, 10.1, (1.437, 95.1)),
    (212.122, 13.05, None),
    (INF, 5, None),  # stop
    (453.386, 1.6, (1.59522, 67.7)),
    (67.582, 36.49, None),
    (250.519, 1.3, (1.89286, 20.4)),
    (41.617, 4.42, (1.8061, 33.3)),
    (-260.662, 8.04, None),
    (69.888, 4.44, (1.6668, 33)),
    (-53.319, 1.3, (1.59522, 67.7)),
    (42.907, 3.59, None),
    (-112.551, 1.1, (1.7725, 49.6)),
    (63.547, 3, None),
    (71.157, 2.95, (1.76182, 26.5)),
    (-3456.991, 2.76, None),
    (67.168, 2.77, (1.68893, 31.1)),
    (-162.677, 3.76, (1.90043, 37.4)),
    (110.06, 1.06, None),
    (146.49, 1.4, (1.90043, 37.4)),
    (58.451, 6.02, (1.497, 81.5)),
    (-64.196, 3.25, None),
    (-101.733, 1.2, (1.755, 52.3)),
    (22.804, 10.05, (1.72047, 34.7)),
    (-33.199, 0.87, None),
    (-26.967, 1.5, (1.6993, 51.1)),
    (48.467, 9.51, (1.51742, 52.4)),
    (-24.871, 0.38, None),
    (-35.8, 1.2, (1.61772, 49.8)),
    (50.064, 0.3, None),
    (44.202, 8.05, (1.71736, 29.5)),
    (-27.006, 1.2, (1.92286, 20.9)),
    (-294.52, 115.01, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12405453B2/table-3")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == 14,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", 1000 / 8)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(D, is_primary=True)

out = {"f": value(lens.paraxial.f2())}
y, u = lens.paraxial.marginal_ray()
out["bf"] = -value(y[-2]) / value(u[-2])
print(json.dumps(out))
