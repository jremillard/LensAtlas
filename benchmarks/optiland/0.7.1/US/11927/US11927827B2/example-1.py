"""Miniature camera lens, 5 elements, 8.11 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 3.37477

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.2264326, -0.01138967, 0.04710091, -0.09399819, 0.1172622, -0.09362472, 0.04763048, -0.01493843, 0.002632889, -0.0002007209),
    3: (0.01548297, -0.05943091, 0.2130992, -0.3822886, 0.4224537, -0.3010684, 0.138622, -0.03998518, 0.006587571, -0.0004744678),
    4: (0.7543238, -0.08293443, 0.1640816, -0.1494988, -0.08653903, 0.3902929, -0.4401323, 0.248767, -0.07220086, 0.008602467),
    5: (-0.723153, -0.04041004, 0.1581639, -0.3322999, 0.7381323, -1.009058, 0.8447449, -0.2919897, -0.07970703, 0.06864608),
    6: (-11.41201, 0.1481442, -0.5981454, 2.879886, -8.247626, 14.94147, -17.22685, 12.27315, -4.938038, 0.8612866),
    7: (9.877481, 0.1318366, 0.01234442, 0.006839746, -0.07328314, 0.1317707, -0.1240035, 0.05364793, -0.00855001, 0.003225761),
    8: (-10.0, -0.1150519, 0.08464915, -0.05450376, 0.03118906, -0.0156971, 0.005947474, -0.001445605, 0.0001940264, -1.080526e-05),
    9: (0.5385719, -0.1405279, 0.04952439, 0.001861292, -0.01411069, 0.007606838, -0.002191016, 0.0003916112, -4.22172e-05, 2.100217e-06),
    10: (7.911292, 0.006342125, -0.06438674, 0.06523173, -0.03326206, 0.009764386, -0.001685124, 0.0001642624, -7.902495e-06, 1.229188e-07),
    11: (0.7484142, 0.01252602, -0.03287659, 0.02252685, -0.007897519, 0.001543629, -0.0001609832, 7.647268e-06, -8.265741e-08, -1.457658e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.8181, None),  # 1
    (1.9042, 1.1907, 1.535),
    (1451.482, 0.0808, None),
    (3.1488, 0.3917, 1.671),
    (1.9628, 0.4859, None),  # 5
    (-3.5738, 0.4145, 1.614),
    (-36.175, 2.0247, None),
    (13.2463, 0.34, 1.535),
    (3.0044, 0.3755, None),
    (55.0469, 0.8747, 1.671),  # 10
    (-4.7795, 0.7099, None),
    (INF, 0.21, 1.517),
    (INF, 0.1012, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11927827B2/example-1")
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


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=17.5)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
