"""Camera lens, 8 elements, 40 mm, f/3.29. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9

POSITIONS = {  # entrance pupil diameter, object distance, d4, d12, d16
    1: (9.99996, INF, 6.30494, 3.1184, 39.618964),
    2: (10.0983, 98.5215, 6.15961, 26.20066, 39.618851),
    3: (10.17, 58.4851, 6.11646, 49.2565, 39.618644),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.8565, -1.3795e-05, -2.1714e-07, -3.2037e-10, -1.6696e-11),
    6: (0.7046, 8.6493e-07, 2.1477e-11, 2.8966e-11, -7.7021e-14),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (-273.7305, 0.9, 1.60738),  # 1
        (15.6446, 3.1901, None),
        (405.5452, 2.6801, 1.6779),
        (-43.7339, d4, None),
        (29.7252, 2.9229, 1.743997),  # 5
        (-54.6146, 2.9655, None),
        (-377.6456, 0.9, 1.548141),
        (22.4502, 2.0, None),
        (INF, 2.0, None),
        (-195.5871, 0.9, 1.717362),  # 10
        (30.8796, 3.8786, 1.518601),
        (-17.6789, d12, None),
        (22.8508, 3.1301, 1.755199),
        (20.2392, 1.8699, None),
        (594.8761, 1.5, 1.699998),  # 15
        (-540.1329, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=1.0, angle=0.0, distance=INF):
    lens = Optic("US8625209B2/example-5")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
epd, distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=20.9)
out["ih_1"] = chief_ray_height(lens)
epd, distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd, distance=distance)
out["m_2"] = magnification(lens)
out["bf_2"] = focus(lens)
epd, distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd, distance=distance)
out["m_3"] = magnification(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
