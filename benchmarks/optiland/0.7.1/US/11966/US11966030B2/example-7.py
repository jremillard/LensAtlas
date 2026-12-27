"""US11966030B2/example-7: zoom lens, 14 elements, 20.617 to 26.802 mm, f/4.12. Optiland 0.7.1.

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
    1: (20.617, 4.12, 23.587, 4.767, 1.0, 10.036),
    2: (26.802, 4.12, 15.707, 3.64, 4.239, 15.804),
}

ASPHERES = {  # surface: K, A4, A5, ... A10
    3: (0.0, 3.5816737e-05, -2.3937693e-06, -3.2341788e-08, 6.2935812e-09, 8.8860872e-11, -1.8230771e-11, 3.8806925e-13),
    4: (0.0, 2.8181319e-05, -2.5079307e-06, -7.8607255e-09, 1.6418839e-09, -1.4838582e-10, 2.9188013e-11, -1.4280793e-12),
    10: (0.0, 4.6273834e-05, -3.9107444e-07, 1.7995092e-07, -4.0188906e-09, -1.2578521e-09, 6.2121478e-11, -6.2487552e-13),
    11: (0.0, 6.5932623e-05, 6.9486685e-07, 3.6793258e-08, 7.3789501e-09, 3.7796441e-10, -1.5471753e-10, 7.7430616e-12),
    17: (0.0, 7.1174964e-07, 4.7209889e-07, -1.3286512e-07, 1.1039354e-08, 3.5916008e-10, -9.6668909e-11, 3.4252859e-12),
    18: (0.0, 9.0712036e-07, -3.9052718e-07, 2.7997124e-08, -8.7558245e-10, -1.4568551e-10, 1.0823575e-11, -7.1189034e-13),
    22: (0.0, -4.7563389e-05, 1.3180024e-06, 7.7425059e-08, -4.6460082e-09, -4.698168e-10, 1.1106969e-10, -7.7800126e-12),
    23: (0.0, -3.2226551e-05, -3.4319459e-07, 3.2104805e-07, -1.3287663e-08, -1.3322015e-09, 1.4823734e-10, -5.7904702e-12),
}  # fmt: skip


def rows(d7, d11, d18, d23):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (39.695, 1.5, (1.92119, 23.96)),  # 1
        (20.29884, 7.846, None),
        (63.0324, 1.5, (1.58313, 59.38)),
        (19.66119, 8.773, None),
        (-70.63009, 2.01, (1.497, 81.61)),  # 5
        (26.83729, 5.25, (1.84666, 23.78)),
        (90.33591, d7, None),
        (22.89876, 3.0, (1.618, 63.33)),
        (319.45534, 7.421, None),
        (-58.08644, 3.0, (1.58313, 59.38)),  # 10
        (-117.44311, d11, None),
        (INF, 1.0, None),  # 12: stop
        (30.63696, 7.444, (1.72047, 34.71)),
        (-18.54761, 1.0, (1.91082, 35.25)),
        (19.72774, 4.711, (1.497, 81.61)),  # 15
        (675.80986, 0.1, None),
        (36.52058, 5.311, (1.4971, 81.56)),
        (-23.87397, d18, None),
        (27.79508, 1.0, (1.788, 47.37)),
        (12.93313, 7.899, (1.497, 81.61)),  # 20
        (24.76814, 3.613, None),
        (-75.32474, 1.632, (1.68948, 31.02)),
        (97.86013, d23, None),
        (1168.45304, 5.943, (1.91082, 35.25)),
        (-63.35665, 15.722, None),  # 25
        (INF, 2.85, (1.5168, 64.2)),
        (INF, 1.134, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11966030B2/example-7")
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
