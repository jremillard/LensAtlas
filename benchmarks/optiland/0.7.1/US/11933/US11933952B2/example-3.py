"""US11933952B2/example-3: zoom lens, 22 elements, 20.64 to 49.75 mm, f/2.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 25

POSITIONS = {  # focal length, F-number, half field, d15, d17, d24, d30
    1: (20.64, 2.76, 49.9, 19.61, 26.7, 1.49, 15.11),
    2: (24.61, 2.76, None, 12.35, 25.35, 11.9, 13.31),
    3: (29.35, 2.76, None, 7.9, 21.6, 22.53, 10.88),
    4: (49.75, 2.76, None, 4.85, 0.97, 55.74, 1.35),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.8474103e-06, -4.516131e-10, 1.1851298e-13, 2.6486862e-18),
    3: (0.0, -7.3163272e-07, 8.9393268e-11, 6.080264e-14, -9.4806063e-17),
    16: (0.0, 4.2073735e-07, 2.3933164e-11, 2.8464856e-13, -1.3886919e-16),
    40: (0.0, 3.5982688e-06, 2.0335853e-09, -4.1062709e-12, 6.2255034e-15),
}  # fmt: skip


def rows(d15, d17, d24, d30):
    """Surfaces 1 to 40: radius, thickness, (index, Abbe number)."""
    return [
        (172.5204, 1.99, (1.73687, 54.31)),  # 1
        (36.8252, 18.68, None),
        (363.9507, 1.99, (1.75873, 27.06)),
        (87.7787, 10.74, None),
        (-95.1319, 2.37, (1.73236, 44.94)),  # 5
        (-699.6016, 5.02, (1.83397, 24.86)),
        (-102.9688, 2.35, None),
        (-79.3675, 2.06, (1.437, 95.1)),
        (1035.9376, 1.0, None),
        (243.8766, 7.61, (1.62987, 35.84)),  # 10
        (-105.1805, 0.12, None),
        (132.7839, 1.5, (1.8995, 21.48)),
        (84.8779, 6.62, None),
        (85.1762, 1.49, (1.75048, 27.52)),
        (58.2589, d15, None),  # 15
        (147.8038, 3.42, (1.883, 40.76)),
        (1636.933, d17, None),
        (440.5701, 4.0, (1.58112, 61.88)),
        (-104.3743, 1.37, (1.85, 27.03)),
        (-310.4428, 0.11, None),  # 20
        (81.74, 4.13, (1.497, 81.61)),
        (848.0321, 11.67, None),
        (83.3225, 5.86, (1.497, 81.61)),
        (-214.0866, d24, None),
        (INF, 1.86, None),  # 25: stop
        (88.925, 4.49, (1.84652, 22.7)),
        (-48.0783, 1.0, (1.86406, 41.59)),
        (85.4545, 4.41, None),
        (-39.1651, 1.0, (1.9, 38)),
        (-648.3566, d30, None),  # 30
        (242.2043, 0.99, (1.83039, 43.31)),
        (42.4613, 9.4, (1.59282, 68.62)),
        (-49.4972, 0.11, None),
        (56.3577, 9.76, (1.497, 81.61)),
        (-54.9337, 2.0, None),  # 35
        (58.4487, 3.81, (1.58643, 61.68)),
        (241.1359, 2.99, None),
        (-115.7992, 1.49, (1.8, 29.84)),
        (41.5952, 5.17, (1.437, 95.1)),
        (5873.8931, 47.34, None),  # 40
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11933952B2/example-3")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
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
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
