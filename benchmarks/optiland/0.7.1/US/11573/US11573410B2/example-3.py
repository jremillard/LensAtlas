"""US11573410B2/example-3: zoom lens, 23 elements, 13.99 to 39.97 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 30

POSITIONS = {  # focal length, F-number, half field, d17, d24, d29
    1: (13.99, 2.8, 48.02, 2.09, 28.66, 8.67),
    2: (39.97, 2.8, 21.26, 26.84, 1.2, 11.38),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 1.8664e-06, -6.57382e-10, 8.07136e-13, -4.17237e-16, 1.14703e-19),
}  # fmt: skip


def rows(d17, d24, d29):
    """Surfaces 1 to 41: radius, thickness, (index, Abbe number)."""
    return [
        (83.409, 2.5, (1.772491, 49.6)),  # 1
        (29.52, 16.93, None),
        (63.802, 2.0, (1.772491, 49.6)),
        (31.287, 18.01, None),
        (-56.871, 2.0, (1.589121, 61.1)),  # 5
        (-559.99, 1.5, None),
        (70.893, 5.61, (1.922851, 18.9)),
        (200.025, 3.93, None),
        (804.203, 7.7, (1.487488, 70.2)),
        (-75.009, 5.45, None),  # 10
        (463.19, 2.0, (1.846651, 23.8)),
        (41.368, 12.0, (1.487488, 70.2)),
        (-175.227, 0.15, None),
        (95.756, 11.57, (1.496996, 81.5)),
        (-56.664, 0.15, None),  # 15
        (47.943, 4.19, (1.772491, 49.6)),
        (110.525, d17, None),
        (447.083, 1.2, (1.754996, 52.3)),
        (22.758, 4.32, None),
        (-117.751, 1.2, (1.496996, 81.5)),  # 20
        (22.853, 4.01, (1.784688, 26.3)),
        (101.016, 4.25, None),
        (-25.396, 1.2, (1.833995, 37.2)),
        (-34.691, d24, None),
        (216.389, 2.74, (1.649995, 65.5)),  # 25
        (-97.018, 0.2, None),
        (62.541, 5.17, (1.496996, 81.5)),
        (-37.393, 1.4, (1.833995, 37.2)),
        (-90.52, d29, None),
        (INF, 1.42, None),  # 30: stop
        (44.514, 5.87, (1.761814, 26.5)),
        (-57.831, 1.5, (1.720465, 34.7)),
        (37.064, 10.68, None),
        (129.264, 1.5, (1.833995, 37.2)),
        (44.467, 5.52, (1.496996, 81.5)),  # 35
        (-47.21, 5.45, None),
        (38.045, 5.67, (1.496996, 81.5)),
        (-29.137, 1.5, (1.833995, 37.2)),
        (34.796, 5.0, None),
        (42.347, 6.97, (1.487488, 70.2)),  # 40
        (-38.007, 40.01, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11573410B2/example-3")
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
