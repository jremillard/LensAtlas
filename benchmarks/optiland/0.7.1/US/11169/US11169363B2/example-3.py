"""US11169363B2/example-3: miniature camera lens, 7 elements, 4.25 mm, f/1.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 4.25 / 1.48
HALF_FIELD = 37.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.826, 0.24, (1.65, 21.54)),  # 1
    (1.5053, 0.336, None),
    (INF, -0.3, None),  # 3: stop
    (1.7413, 0.8596, (1.544, 55.57)),
    (59.7949, 0.0565, None),  # 5
    (6.9209, 0.24, (1.671, 19.24)),
    (4.225, 0.25, None),
    (INF, 0.265, None),
    (4.6022, 0.24, (1.671, 19.24)),
    (4.7826, 0.2342, None),  # 10
    (-2.5582, 0.5006, (1.544, 55.57)),
    (-1.7368, 0.0215, None),
    (2.928, 0.3904, (1.65, 21.54)),
    (3.1159, 0.6441, None),
    (9.3164, 0.3656, (1.584, 30.1)),  # 15
    (2.0114, 0.5, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.2183, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.169698, -2.916211e-02, -2.642815e-02, 2.956082e-02, -2.854403e-02, 1.124099e-02, -1.508383e-03, 0.0),
    2: (-1.447774, -5.084594e-02, -4.469231e-02, 6.548798e-02, -5.418029e-02, 2.031199e-02, -2.761904e-03, 0.0),
    4: (-0.5374961, -2.316704e-02, -3.237595e-02, 5.71901e-02, -2.799258e-02, 5.027833e-03, 0.0, 0.0),
    5: (-90.0, -1.460024e-01, 1.875426e-01, -1.177523e-01, 4.221726e-02, -7.536024e-03, 4.573189e-04, 0.0),
    6: (-90.0, -1.744514e-01, 2.740683e-01, -1.78973e-01, 3.773573e-02, 1.349325e-02, -5.54777e-03, 0.0),
    7: (-76.29088, 1.897558e-02, 3.74699e-03, 7.62123e-02, -9.84516e-02, 5.042907e-02, -6.301311e-03, 0.0),
    9: (-2.606205, -1.504916e-01, 1.241283e-01, -2.238839e-01, 1.855278e-01, -7.715605e-02, 6.318477e-03, 4.557865e-03),
    10: (-0.2917419, -1.258073e-01, 6.383375e-02, -6.311258e-02, -4.19404e-03, 3.405163e-02, -1.844734e-02, 3.489137e-03),
    11: (-12.12163, -8.121662e-02, 7.875334e-02, -8.252795e-02, 4.541785e-02, -8.604213e-03, 0.0, 0.0),
    12: (-1.102151, -1.039058e-01, 2.199992e-01, -3.423132e-01, 3.051581e-01, -1.518781e-01, 4.032205e-02, -4.410437e-03),
    13: (-37.80939, 3.074194e-02, -9.459426e-02, 6.833563e-02, -2.67567e-02, 4.465118e-03, -1.874998e-04, -5.948036e-06),
    14: (-27.21313, 1.299202e-02, -7.435829e-02, 5.765327e-02, -2.4777e-02, 5.722519e-03, -6.632303e-04, 3.05757e-05),
    15: (1.588483, -2.52305e-01, 1.01928e-01, -3.23903e-02, 8.8401e-03, -1.584331e-03, 1.551362e-04, -6.346097e-06),
    16: (-8.126166, -1.454662e-01, 6.81018e-02, -2.297676e-02, 5.105256e-03, -6.834556e-04, 4.89369e-05, -1.429997e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11169363B2/example-3")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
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
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[15:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
