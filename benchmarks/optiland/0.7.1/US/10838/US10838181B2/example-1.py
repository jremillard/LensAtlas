"""US10838181B2/example-1: zoom lens, 28 elements, 4.668 to 58.586 mm, f/1.86 to 2.67. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 34

POSITIONS = {  # focal length, F-number, d21, d30, d33
    1: (4.668, 1.86, 0.726, 44.474, 9.48),
    2: (58.586, 2.67, 47.183, 5.772, 1.725),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0, 2.1935986e-06, -5.0602429e-10, 9.2543372e-14, -2.1340794e-17, 1.3094908e-20, -8.8381246e-25, -2.7337631e-27, 1.280932e-30, -1.8339686e-34),
    3: (0.0, -4.8514385e-07, -8.4353254e-11, -1.853768e-12, 2.7757879e-15, -5.6973394e-18, 1.1850385e-20, -1.33065e-23, 7.2223093e-27, -1.5476582e-30),
    12: (0.0, 1.2227839e-06, -9.0152102e-11, -3.6643047e-13, 1.2047269e-15, -4.2351771e-18, 9.0596803e-21, -1.1002102e-23, 7.0253554e-27, -1.8330673e-30),
    35: (0.0, -2.8441059e-06, -6.5929982e-11, 2.5648563e-11, -3.269383e-13, 2.5112072e-15, -1.1779118e-17, 3.2475601e-20, -4.8092328e-23, 2.942526e-26),
}  # fmt: skip


def rows(d21, d30, d33):
    """Surfaces 1 to 54: radius, thickness, (index, Abbe number)."""
    return [
        (641.66259, 3.0, (1.801, 34.97)),  # 1
        (33.75559, 17.0, None),
        (123.74146, 2.0, (1.497, 81.54)),
        (56.40159, 16.0, None),
        (-72.32584, 1.93, (1.95375, 32.32)),  # 5
        (-202.10991, 0.3, None),
        (136.61972, 6.58, (1.84666, 23.78)),
        (-277.46991, 0.75, None),
        (-2306.32677, 6.35, (1.53775, 74.7)),
        (-94.09392, 6.161, None),  # 10
        (114.61313, 7.66, (1.43875, 94.66)),
        (-181.77945, 4.121, None),
        (-77.0472, 1.8, (1.801, 34.97)),
        (-126.53361, 0.12, None),
        (184.9396, 1.8, (1.95375, 32.32)),  # 15
        (64.495, 16.61, (1.43875, 94.66)),
        (-57.48031, 0.12, None),
        (266.7557, 7.67, (1.43387, 95.18)),
        (-90.09519, 0.12, None),
        (54.93968, 4.52, (1.72916, 54.68)),  # 20
        (95.88929, d21, None),
        (39.58867, 0.8, (2.001, 29.13)),
        (15.50502, 4.869, None),
        (-33.46164, 0.8, (1.91082, 35.25)),
        (81.635, 5.02, (1.80518, 25.42)),  # 25
        (-15.766, 0.81, (1.7725, 49.6)),
        (73.45119, 0.12, None),
        (34.32104, 5.74, (1.69895, 30.13)),
        (-17.416, 0.8, (1.95375, 32.32)),
        (-74.84673, d30, None),  # 30
        (-33.5498, 0.81, (1.72916, 54.68)),
        (59.17, 2.39, (1.84661, 23.88)),
        (-1406.19646, d33, None),
        (INF, 1.0, None),  # 34: stop
        (64.73762, 5.71, (1.8061, 40.88)),  # 35
        (-72.62275, 0.12, None),
        (131.85587, 5.18, (1.51742, 52.43)),
        (-44.215, 1.0, (1.95375, 32.32)),
        (-230.8191, 34.525, None),
        (251.98617, 3.39, (1.84661, 23.88)),  # 40
        (-68.85375, 1.398, None),
        (41.85229, 6.01, (1.58913, 61.13)),
        (-51.641, 1.0, (1.95375, 32.32)),
        (26.58227, 1.645, None),
        (30.9209, 9.46, (1.53775, 74.7)),  # 45
        (-26.311, 1.0, (1.95375, 32.32)),
        (-89.90422, 0.12, None),
        (69.93761, 5.69, (1.48749, 70.24)),
        (-35.79182, 0.2, None),
        (INF, 1.0, (1.51633, 64.14)),  # 50
        (INF, 5.419, None),
        (INF, 33.0, (1.60859, 46.44)),
        (INF, 13.2, (1.51633, 64.05)),
        (INF, 5.503, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10838181B2/example-1")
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
    # From surface 49, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[48:-1])
    )
print(json.dumps(out))
