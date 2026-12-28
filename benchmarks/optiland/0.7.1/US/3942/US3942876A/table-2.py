"""US3942876A/table-2: telephoto lens, 6 elements, 135 mm, f/2.3. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7

ROWS = [  # radius, thickness, (index, Abbe number)
    (45.6583, 12.15, (1.6228, 56.9)),
    (-3538.8, 0.34, None),
    (45.5236, 11.13, (1.5168, 64.2)),
    (77.8311, 4.64, None),
    (-145.2645, 3.51, (1.80518, 25.5)),
    (35.1509, 9.61, None),
    (INF, 9.61, None),  # stop
    (95.1885, 6.93, (1.64769, 33.8)),
    (-44.2681, 4.58, None),
    (-37.3576, 2, (1.6223, 53.1)),
    (-95.1509, None, None),  # 11: changes when focusing
    (62.1185, 2, (1.54814, 45.8)),
    (44.4264, 59.67, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, stop, object_distance=INF):
    lens = Optic("US3942876A/table-2")
    lens.surfaces.add(index=0, thickness=object_distance)
    for i, (radius, thickness, glass) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == stop,
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focused(focus_space):
    rows = list(ROWS)
    rows[10] = (rows[10][0], focus_space, None)
    return build(rows, STOP)


lens = focused(0.87)
lens.set_aperture("EPD", 135 / 2.3)
lens.fields.set_type("angle")
lens.fields.add(y=0)
y, u = lens.paraxial.marginal_ray()
out = {"f": value(lens.paraxial.f2()), "bf": -value(y[-2]) / value(u[-2])}

corrector = build([ROWS[-2], (ROWS[-1][0], 0.0, None)], 1)
corrector.set_aperture("EPD", 1.0)
corrector.fields.set_type("angle")
corrector.fields.add(y=0)
out["f_corrector"] = value(corrector.paraxial.f2())
print(json.dumps(out))
