"""US12282143B2/example-21: zoom lens, 19 elements, 28.84 to 97.01 mm, f/4.12. Optiland 0.7.1.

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
    1: (28.84, 4.12, 43.5, 1.29, 40.32, 0.99, 37.65),
    2: (97.01, 4.12, None, 40.63, 0.99, 25.27, 13.37),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    8: (0.0, 3.9575742e-06, -2.7208674e-09, -2.4744285e-12, 1.4049783e-14, -6.0853178e-18, -1.0191091e-21, 7.1251706e-25, -5.9331915e-26, 7.5569713e-29),
    9: (0.0, -3.6426457e-06, 8.5441153e-09, -1.2477429e-10, 4.6883518e-13, 3.7617081e-16, -8.9337517e-18, -9.914922e-22, 1.7323222e-22, -3.6399745e-25),
    18: (0.0, -2.6212771e-06, 5.6002395e-09, -9.7199836e-12, -4.6573393e-15, 1.0656352e-16, 4.7560411e-20, -1.6732733e-21, 5.3689012e-25, -5.036104e-27),
    19: (0.0, 6.4068605e-06, 5.1597799e-09, -7.5428429e-12, 2.2868424e-14, 6.5187452e-18, -2.3431342e-19, -2.1441267e-22, -1.3760058e-24, -2.9990921e-27),
    28: (0.0, -4.3921566e-07, 4.1572203e-09, 1.4326791e-12, 3.2689494e-14, -1.7643495e-17, 4.692488e-20, -2.9459527e-22, 1.6936141e-25, -3.5398846e-28),
    29: (0.0, 9.2831084e-07, 1.3344013e-09, 7.7258811e-12, -8.3334084e-16, 4.1035723e-17, -2.8347877e-24, -1.5078373e-26, -4.8949122e-25, 7.5134828e-29),
}  # fmt: skip


def rows(d7, d16, d22, d27):
    """Surfaces 1 to 37: radius, thickness, (index, Abbe number)."""
    return [
        (-348.1113, 3.1006, (1.85883, 30)),  # 1
        (180.5869, 12.0987, (1.603, 65.44)),
        (-189.8806, 0.0302, None),
        (149.9913, 5.064, (1.883, 40.69)),
        (439.5982, 0.0309, None),  # 5
        (74.0625, 5.7859, (1.7725, 49.62)),
        (125.277, d7, None),
        (268.6419, 2.5007, (1.85135, 40.1)),
        (21.1159, 14.2821, None),
        (-25.0929, 1.5009, (1.6956, 59.05)),  # 10
        (8927.1489, 0.4342, None),
        (-289.9144, 3.3394, (1.72, 43.61)),
        (-42.0498, 1.5091, (1.53775, 74.7)),
        (106.5601, 0.0296, None),
        (80.7815, 5.0252, (1.59551, 39.21)),  # 15
        (-46.2765, d16, None),
        (INF, 1.567, None),  # 17: stop
        (40.499, 6.38, (1.4971, 81.56)),
        (-78.4749, 4.8281, None),
        (70.1839, 1.3499, (1.9165, 31.6)),  # 20
        (31.197, 10.6191, (1.497, 81.61)),
        (-38.4222, d22, None),
        (-88.4024, 0.9995, (1.6516, 58.54)),
        (20.3135, 5.4319, (1.61293, 36.94)),
        (-53.2078, 0.0299, None),  # 25
        (-89.6393, 1.0003, (1.72916, 54.68)),
        (56.3981, d27, None),
        (-97.0042, 4.9972, (1.58313, 59.38)),
        (-40.5088, 0.0292, None),
        (138.9936, 10.2103, (1.53775, 74.7)),  # 30
        (-30.7146, 0.3302, None),
        (-29.7685, 1.8002, (1.91082, 35.25)),
        (123.2695, 1.303, None),
        (103.8496, 11.1887, (1.55215, 71.99)),
        (-40.4744, 13.7468, None),  # 35
        (INF, 4.9, (1.51633, 64.14)),
        (INF, 35.9682, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12282143B2/example-21")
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
