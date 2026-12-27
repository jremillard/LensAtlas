"""US12282143B2/example-26: zoom lens, 19 elements, 28.85 to 97.02 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d7, d16, d22, d27
    1: (28.85, 4.12, 43.5, 1.27, 40.14, 0.98, 39.49),
    2: (97.02, 4.12, None, 40.49, 0.92, 26.29, 14.18),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    8: (0.0, 3.9795336e-06, -2.7641361e-09, -2.432564e-12, 1.3847735e-14, -5.8690617e-18, -1.0051399e-21, 7.1438785e-25, -5.9332548e-26, 7.5571379e-29),
    9: (0.0, -3.6577978e-06, 8.3934994e-09, -1.2503197e-10, 4.6799975e-13, 3.7619157e-16, -8.9337581e-18, -9.6608071e-22, 1.7323575e-22, -3.6405828e-25),
    18: (0.0, -2.5361979e-06, 5.6311657e-09, -9.8056666e-12, -5.4466648e-15, 1.0651046e-16, 4.7573965e-20, -1.648113e-21, 5.9010778e-25, -5.0361155e-27),
    19: (0.0, 6.3703013e-06, 5.0971676e-09, -7.6892623e-12, 2.2285042e-14, 3.2900626e-18, -2.0552573e-19, -2.336188e-22, -1.4029961e-24, -2.9986965e-27),
    28: (0.0, -6.3031971e-07, 4.1838214e-09, 1.4322643e-12, 3.2653942e-14, -1.8335112e-17, 4.6929876e-20, -2.9316111e-22, 1.6944646e-25, -3.5363576e-28),
    29: (0.0, 1.0480016e-06, 1.3023549e-09, 7.722243e-12, -1.004358e-15, 4.0962324e-17, 1.2587198e-23, -1.2846555e-26, -4.912727e-25, 7.3578613e-29),
}  # fmt: skip


def rows(d7, d16, d22, d27):
    """Surfaces 1 to 37: radius, thickness, (index, Abbe number)."""
    return [
        (-244.4039, 3.101, (1.85883, 30)),  # 1
        (255.9183, 11.3332, (1.5995, 65.57)),
        (-168.3783, 0.4581, None),
        (166.9989, 5.7362, (1.8485, 43.79)),
        (1029.0168, 0.0299, None),  # 5
        (75.0191, 5.9013, (1.755, 52.34)),
        (130.5601, d7, None),
        (280.2537, 2.5, (1.85135, 40.1)),
        (20.7964, 14.6364, None),
        (-23.897, 1.4991, (1.6956, 59.05)),  # 10
        (-295.9567, 0.5475, None),
        (-119.4193, 2.0138, (1.6652, 47.31)),
        (-55.7109, 1.5091, (1.55332, 71.68)),
        (1518.5449, 0.0308, None),
        (149.1899, 5.247, (1.5927, 35.27)),  # 15
        (-37.1962, d16, None),
        (INF, 1.1106, None),  # 17: stop
        (41.0042, 6.5741, (1.4971, 81.56)),
        (-80.5476, 4.661, None),
        (73.9293, 2.0101, (1.9165, 31.6)),  # 20
        (32.0579, 10.4658, (1.497, 81.61)),
        (-38.0728, d22, None),
        (-90.1963, 1.0002, (1.6516, 58.62)),
        (20.9207, 5.1135, (1.61293, 36.96)),
        (-60.9187, 0.0306, None),  # 25
        (-122.684, 0.9991, (1.6968, 55.53)),
        (53.0679, d27, None),
        (-102.1371, 5.0324, (1.58313, 59.38)),
        (-41.0281, 0.2455, None),
        (154.2909, 10.1234, (1.53775, 74.7)),  # 30
        (-30.9868, 0.3904, None),
        (-29.8812, 1.8009, (1.91082, 35.25)),
        (105.2297, 0.5911, None),
        (91.9474, 11.9676, (1.55332, 71.68)),
        (-38.8184, 13.7468, None),  # 35
        (INF, 4.9, (1.51633, 64.14)),
        (INF, 34.0689, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12282143B2/example-26")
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
    # From surface 35, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[34:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
