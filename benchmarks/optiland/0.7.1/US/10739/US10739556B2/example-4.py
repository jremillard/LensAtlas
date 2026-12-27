"""US10739556B2/example-4: telephoto lens, 16 elements, 242.541 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 242.541 / 4.12

ROWS = [  # radius, thickness, (index, Abbe number)
    (438.62055, 4.341, (1.48749, 70.24)),  # 1
    (-438.62055, 0.304, None),
    (89.79334, 9.252, (1.497, 81.54)),
    (-293.78721, 1.868, (1.6516, 58.62)),
    (178.26171, 1.572, None),  # 5
    (51.77411, 2.111, (1.51742, 52.43)),
    (35.69169, 10.419, (1.497, 81.54)),
    (100.73818, 10.783, None),
    (60.82735, 4.246, (1.90366, 31.31)),
    (133.7691, 1.965, (1.8061, 40.93)),  # 10
    (35.49136, 15.648, None),
    (41.87137, 1.27, (1.60562, 43.71)),
    (27.99728, 7.655, (1.497, 81.54)),
    (381.56007, 9.769, None),
    (INF, 3.471, None),  # 15: stop
    (325.43949, 1.012, (1.8515, 40.78)),
    (50.38386, 2.859, None),
    (-78.67246, 0.884, (1.72916, 54.09)),
    (33.78564, 3.389, (1.84666, 23.78)),
    (108.44583, 7.422, None),  # 20
    (126.22095, 2.663, (1.89286, 20.36)),
    (46.76052, 7.711, (1.67003, 47.2)),
    (-114.04463, 19.812, None),
    (128.10953, 5.096, (1.60342, 38.03)),
    (-93.31371, 15.69, None),  # 25
    (-109.12859, 1.72, (1.72916, 54.68)),
    (-794.71155, 68.816, None),
    (INF, 3.2, (1.5168, 64.2)),
    (INF, 0.021, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10739556B2/example-4")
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
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
# From surface 27, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[26:-1])
)
print(json.dumps(out))
