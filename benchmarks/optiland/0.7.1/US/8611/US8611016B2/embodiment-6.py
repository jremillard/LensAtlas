"""US8611016B2/embodiment-6: zoom lens, 16 elements, 46.349 to 169.747 mm, f/4.12 to 5.77. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d8, d10, d19, d26, d28
    1: (46.3493, 4.12022, 13.4101, 1.0, 5.3504, 29.1399, 8.3176, 8.4469, 16.959503),
    2: (88.6883, 5.25319, 6.8484, 16.8403, 5.209, 13.441, 9.5926, 7.1719, 16.958778),
    3: (169.7469, 5.7681, 3.6392, 31.1023, 3.3881, 1.0, 3.1, 13.6646, 16.956635),
}

ASPHERES = {  # surface: K, A4, A6
    11: (0.0, -1.03291e-05, -1.0382e-08),
    12: (0.0, 3.42299e-06, 1.28109e-08),
    17: (0.0, -2.26941e-05, 6.90506e-10),
}  # fmt: skip


def rows(d5, d8, d10, d19, d26, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (65.8718, 1.0, (1.80518, 25.5)),  # 1
        (42.076, 5.0071, (1.497, 81.6)),
        (-430.7957, 0.15, None),
        (56.9437, 3.3693, (1.48749, 70.4)),
        (-1501.2582, d5, None),  # 5
        (480.8986, 0.9, (1.8061, 33.3)),
        (15.4702, 2.1958, (1.94595, 18)),
        (29.1904, d8, None),
        (-32.6945, 0.7, (1.62041, 60.3)),
        (268.8343, d10, None),  # 10
        (18.8613, 4.1011, (1.7143, 38.9)),
        (-243.2593, 1.5, None),
        (INF, 1.5179, None),  # 13: stop
        (114.1109, 0.8, (1.90366, 31.3)),
        (13.4202, 3.8404, (1.497, 81.6)),  # 15
        (207.0492, 6.5947, None),
        (22.8725, 3.8694, (1.5067, 70.5)),
        (-25.5727, 0.8, (1.80518, 25.5)),
        (-33.552, d19, None),
        (20.8758, 0.6, (1.83481, 42.7)),  # 20
        (12.7487, 3.6452, None),
        (-35.3373, 0.6, (1.7725, 49.6)),
        (19.8557, 2.9965, (1.76182, 26.6)),
        (-45.8844, 0.15, None),
        (50.6575, 0.8149, (1.7725, 49.6)),  # 25
        (18.8776, d26, None),
        (17.4788, 3.1995, (1.5168, 64.2)),
        (29.6952, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8611016B2/embodiment-6")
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
