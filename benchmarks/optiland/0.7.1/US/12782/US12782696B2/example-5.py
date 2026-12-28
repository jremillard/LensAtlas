"""US12782696B2/example-5: camera lens, 7 elements, 15.4 mm, f/1.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7  # not given in the patent
EPD = 15.4 / 1.6
HALF_FIELD = 17.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (24.1852, 1.602, (1.8108, 46.5)),  # 1
    (65.0858, 0.2, None),
    (11.3761, 1.56, (1.89126, 40.8)),
    (13.9166, 1.42, None),
    (-17.5996, 0.6, (1.73902, 32.23)),  # 5
    (10.4013, 1.474, None),
    (INF, 1.566, None),  # 7: stop
    (15.1455, 3.464, (1.89126, 40.8)),
    (-26.1438, 0.885, None),
    (17.0821, 4.45, (1.62172, 63.39)),  # 10
    (-7.4849, 2.5, (1.86746, 25.15)),
    (-14.3048, 3.833, None),
    (-7.0976, 0.797, (1.69804, 31.14)),
    (-25.4844, 0.5, None),
    (INF, 0.5, (1.5168, 64.2)),  # 15
    (INF, 2.572, None),
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 1.077, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12782696B2/example-5")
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
