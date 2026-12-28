"""US11092790B2/example-3: telephoto lens, 8 elements, 48.436 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 48.436 / 2.4
HALF_FIELD = 10.8

ROWS = [  # radius, thickness, (index, Abbe number)
    (23.922, 4.6, (1.83481, 42.73)),  # 1
    (44.82386, 0.45, None),
    (18.87661, 6.96, (1.618, 63.4)),
    (-35.783, 1.0, (1.60342, 38.01)),
    (11.32301, 5.82, None),  # 5
    (INF, 8.62, None),  # 6: stop
    (-10.83681, 3.75, (1.59551, 39.23)),
    (59.352, 4.46, (1.618, 63.4)),
    (-17.0153, 0.2, None),
    (INF, 3.03, (1.85026, 32.27)),  # 10
    (-54.11358, 4.57, None),
    (352.20715, 4.69, (1.497, 81.59)),
    (-19.122, 1.0, (1.54814, 45.83)),
    (-37.04692, 10.0, None),
    (INF, 1.0, (1.5168, 64.2)),  # 15
    (INF, 10.542, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11092790B2/example-3")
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
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[13:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
