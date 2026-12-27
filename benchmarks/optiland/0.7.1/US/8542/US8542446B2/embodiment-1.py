"""US8542446B2/embodiment-1: zoom lens, 14 elements, 4.448 to 65.445 mm, f/3.44 to 6.16. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 21

POSITIONS = {  # focal length, F-number, half field, d6, d12, d21, d23, d27
    1: (4.4482, 3.44055, 22.5359, 0.3, 16.7953, 3.4276, 2.0635, 0.482388),
    2: (17.0693, 4.49104, None, 10.7372, 5.1183, 9.1186, 2.6166, 0.508588),
    3: (65.4446, 6.16167, None, 21.3604, 0.3, 10.4391, 6.6167, 0.453829),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -5.63481e-04, 3.11555e-05, -8.1775e-07, 8.06105e-09, 0.0),
    8: (0.0, -8.76674e-04, -1.1242e-05, 2.70324e-06, -1.33807e-07, 0.0),
    13: (0.0, -7.29201e-04, -1.17969e-05, -6.10823e-06, 6.74583e-07, -4.4824e-08),
    14: (0.0, 8.59168e-05, -2.47587e-05, -1.87567e-06, 1.46231e-07, -2.05601e-08),
    24: (0.0, -6.47588e-04, 8.67198e-05, -5.62682e-06, 1.9311e-07, -4.72323e-09),
    25: (0.0, -7.33472e-04, 3.89493e-05, -1.04425e-06, -4.32516e-08, 0.0),
}  # fmt: skip


def rows(d6, d12, d21, d23, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (39.1223, 0.75, (1.84666, 23.8)),  # 1
        (24.3413, 0.01, (1.56732, 42.8)),
        (24.3413, 2.5725, (1.497, 81.6)),
        (669.018, 0.15, None),
        (24.1295, 1.7968, (1.72916, 54.7)),  # 5
        (79.1625, d6, None),
        (40.4152, 0.5, (1.87702, 37)),
        (4.9264, 3.7058, None),
        (-8.3381, 0.3, (1.72916, 54.7)),
        (-88.0181, 0.2287, None),  # 10
        (27.6301, 1.2146, (1.94595, 18)),
        (-34.0763, d12, None),
        (5.6165, 2.1545, (1.58332, 59.1)),
        (-22.7857, 0.5034, None),
        (8.0734, 1.2625, (1.497, 81.6)),  # 15
        (-490.3546, 0.01, (1.56732, 42.8)),
        (-490.3546, 0.3, (1.90366, 31.3)),
        (4.8127, 0.3581, None),
        (12.1596, 1.2029, (1.52996, 55.8)),
        (-11.6483, 0.4, None),  # 20
        (INF, d21, None),  # 21: stop
        (30.1612, 0.5, (1.883, 40.8)),
        (8.209, d23, None),
        (9.6856, 2.2303, (1.52996, 55.8)),
        (-93.787, 2.3643, None),  # 25
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8542446B2/embodiment-1")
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
