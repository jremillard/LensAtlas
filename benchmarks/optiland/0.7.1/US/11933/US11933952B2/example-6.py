"""US11933952B2/example-6: zoom lens, 22 elements, 20.65 to 49.76 mm, f/2.76. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 26

POSITIONS = {  # focal length, F-number, half field, d16, d18, d25, d31
    1: (20.65, 2.76, 49.9, 19.23, 27.65, 1.5, 16.32),
    2: (24.62, 2.76, None, 12.32, 25.92, 12.16, 14.29),
    3: (29.36, 2.76, None, 7.99, 21.92, 23.12, 11.67),
    4: (49.76, 2.76, None, 4.75, 0.97, 57.53, 1.45),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.8580671e-06, -4.5998264e-10, 1.2132808e-13, 2.3698201e-18),
    3: (0.0, -6.0421948e-07, -1.4938535e-11, 1.139976e-13, -1.0659965e-16),
    17: (0.0, 3.4884674e-07, -3.1009283e-12, 3.2914025e-13, -1.7131087e-16),
    41: (0.0, 3.466911e-06, 2.2750145e-09, -4.7850754e-12, 6.9927269e-15),
}  # fmt: skip


def rows(d16, d18, d25, d31):
    """Surfaces 1 to 41: radius, thickness, (index, Abbe number)."""
    return [
        (184.8835, 2.0, (1.7137, 55.82)),  # 1
        (37.261, 18.85, None),
        (405.8269, 1.96, (1.76143, 27.58)),
        (80.7336, 10.86, None),
        (-100.6377, 2.0, (1.73718, 54.28)),  # 5
        (-436.6554, 0.13, None),
        (-656.656, 4.77, (1.81812, 24.09)),
        (-106.3023, 2.38, None),
        (-75.4683, 2.0, (1.437, 95.1)),
        (4065.468, 0.97, None),  # 10
        (155.4039, 8.48, (1.61236, 37.91)),
        (-111.1333, 0.11, None),
        (139.9466, 1.5, (1.88198, 20.9)),
        (79.6391, 6.93, None),
        (83.3706, 1.49, (1.7233, 28.83)),  # 15
        (58.3587, d16, None),
        (140.3543, 3.49, (1.88805, 39.2)),
        (1303.5886, d18, None),
        (463.9747, 3.83, (1.59322, 61.41)),
        (-113.7095, 1.32, (1.84459, 26.97)),  # 20
        (-362.6565, 0.12, None),
        (85.0659, 3.61, (1.497, 81.61)),
        (479.5115, 8.2, None),
        (78.7164, 5.92, (1.497, 81.61)),
        (-236.9218, d25, None),  # 25
        (INF, 1.5, None),  # 26: stop
        (92.3206, 4.36, (1.8467, 22.66)),
        (-50.4925, 1.0, (1.85878, 42.01)),
        (95.1575, 4.2, None),
        (-41.6829, 0.99, (1.89999, 37.68)),  # 30
        (-1492.669, d31, None),
        (243.3999, 1.0, (1.84371, 40.91)),
        (44.9547, 9.02, (1.59282, 68.62)),
        (-50.5439, 0.42, None),
        (57.2592, 9.47, (1.497, 81.61)),  # 35
        (-56.2624, 2.37, None),
        (65.6181, 4.0, (1.54858, 63.13)),
        (1000.7342, 2.7, None),
        (-96.7795, 1.5, (1.79344, 30.09)),
        (47.1173, 4.64, (1.437, 95.1)),  # 40
        (4148.9616, 47.99, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11933952B2/example-6")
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
