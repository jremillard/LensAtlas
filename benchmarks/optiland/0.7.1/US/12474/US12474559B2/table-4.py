"""US12474559B2/table-4: microscope objective, 15 elements, 5 mm, NA 1.25. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, d14
    1: (12.5, 0.81),
    2: (12.5, 0.41),
    3: (12.5, 0.2),
}


def rows(d14):
    """Radius, thickness, index."""
    return [
        (10.034, 3.55, 1.834),  # 1
        (2114.1228, 1.47, 1.59349),
        (6.2365, 5.06, None),
        (-6.4885, 7.98, 1.76684),
        (214.1266, 5.33, 1.456),  # 5
        (-9.8794, 0.2, None),
        (-25.4598, 1.0, 1.73211),
        (33.5297, 4.69, 1.43385),
        (-18.2759, d14, None),
        (21.8423, 7.91, 1.433852),  # 10
        (-13.4781, 1.0, 1.73211),
        (-41.1338, 0.2, None),
        (15.0, 7.94, 1.433852),
        (-26.6111, 1.0, 1.673),
        (541.5427, 0.2, None),  # 15
        (13.4399, 6.08, 1.456),
        (-30.4248, 1.03, 1.61266),
        (191.2221, 0.2, None),
        (6.9675, 2.88, 1.673),
        (7.9258, 0.2, None),  # 20
        (4.8286, 4.5, 2.07141),
        (1.7124, 0.39, 1.458504),
        (INF, 0.33945, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12474559B2/table-4")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


out = {}
for position, (epd, *spaces) in POSITIONS.items():
    if position == 2:  # the only setting with a printed focal length
        out[f"f_{position}"] = value(build(rows(*spaces), epd).paraxial.f2())
print(json.dumps(out))
