"""US11966030B2/example-10: zoom lens, 14 elements, 20.6 to 33.99 mm, f/4.11. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, d7, d11, d18, d23
    1: (20.6, 4.11, 17.46, 7.56, 7.45, 5.08),
    2: (28.03, 4.08, 7.85, 6.45, 11.97, 11.28),
    3: (33.99, 4.11, 2.54, 5.17, 16.41, 13.43),
}

ASPHERES = {  # surface: K, A4, A5, ... A10
    3: (0.0, 4.1300441e-05, -2.4033683e-06, -4.8681225e-08, 5.3290405e-09, 1.7877787e-10, -1.7943006e-11, 3.2566028e-13),
    4: (0.0, 3.0099143e-05, -1.6543125e-06, -8.7456445e-08, 1.0604481e-09, -9.8343487e-12, 3.5349032e-11, -1.6366418e-12),
    10: (0.0, 5.8666005e-05, -1.1082747e-07, -2.0831316e-08, 3.2732275e-08, -5.0650804e-09, 3.6587411e-10, -1.0976748e-11),
    11: (0.0, 6.2126215e-05, -1.8583677e-06, 6.8611949e-07, -1.0884906e-07, 1.1559071e-08, -6.5016237e-10, 1.5338197e-11),
    17: (0.0, -9.5480325e-06, 8.5764274e-07, -1.3625695e-07, 4.6449896e-09, 8.2283721e-10, -8.4896133e-11, 2.3243095e-12),
    18: (0.0, 5.143665e-06, 3.5383265e-07, -5.7514914e-08, 1.6762465e-09, 1.7360953e-10, -1.4084261e-11, 8.0801659e-14),
    22: (0.0, -2.2230188e-05, -2.5662668e-06, 6.2977636e-08, 1.5501381e-08, -1.3231686e-09, 7.9174894e-11, -4.3970839e-12),
    23: (0.0, -1.4798556e-06, -3.9669057e-06, 1.9581443e-07, 1.5953243e-08, -8.6203549e-10, -4.6746994e-11, 2.4548978e-12),
}  # fmt: skip


def rows(d7, d11, d18, d23):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (42.2962, 1.4, (1.95906, 17.47)),  # 1
        (21.1899, 6.3511, None),
        (61.1798, 2.29, (1.58313, 59.46)),
        (19.1309, 9.1788, None),
        (-56.2094, 1.21, (1.497, 81.6)),  # 5
        (26.1773, 4.79, (1.84667, 23.79)),
        (137.3349, d7, None),
        (44.7695, 2.45, (1.91082, 35.25)),
        (INF, 7.0374, None),
        (-36.7101, 2.75, (1.68863, 31.2)),  # 10
        (-44.4975, d11, None),
        (INF, 1.2008, None),  # 12: stop
        (25.975, 6.98, (1.48749, 70.44)),
        (-25.975, 0.8, (1.757, 47.71)),
        (19.424, 3.85, (1.497, 81.61)),  # 15
        (INF, 1.4526, None),
        (39.3908, 6.8, (1.49648, 81.3)),
        (-22.7697, d18, None),
        (41.5939, 1.15, (1.90366, 31.31)),
        (16.6618, 4.85, (1.497, 81.61)),  # 20
        (42.3986, 4.7645, None),
        (-45.8664, 1.5, (1.6935, 53.2)),
        (-277.6916, d23, None),
        (-254.4443, 6.55, (1.8707, 40.73)),
        (-45.2499, 17.0778, None),  # 25
        (INF, 3.2, (1.5168, 64.2)),
        (INF, 2.05, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11966030B2/example-10")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
print(json.dumps(out))
