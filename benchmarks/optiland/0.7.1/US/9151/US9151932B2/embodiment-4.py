"""Mirror telephoto lens, 292.5 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d13, d16, d18, d20
    1: (INF, 0.945, 18.438041, 49.944011, 1.023017),
    2: (2831.156394, 14.011863, 5.371177, 49.944011, 1.011356),
}


def rows(d13, d16, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (236.336, 6.75, 1.5168),  # 1
        (INF, 51.0, None),
        (-146.726, 6.0, 1.5168),
        (-214.196, -6.0, "mirror"),
        (-146.726, -48.75, None),  # 5
        (-54.304, -3.75, 1.497),
        (-290.668, -0.525, None),
        (839.663, -3.0, 1.7725),
        (-158.25, 3.0, "mirror"),
        (839.663, 0.525, None),  # 10
        (-290.668, 3.75, 1.497),
        (-54.304, 19.875, None),
        (INF, d13, None),
        (-533.073, 3.0, 1.834),
        (-44.008, 1.13, 1.618),  # 15
        (27.188, d16, None),
        (34.011, 3.0, 1.48749),
        (116.817, d18, None),
        (INF, 2.0, 1.5168),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9151932B2/embodiment-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
# The patent leaves out the minus sign.
out["m_2"] = abs(magnification(lens))
print(json.dumps(out))
