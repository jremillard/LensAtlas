"""US7301707B2/library-1: 32-element immersion lithography projection lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVE = 0.193
NA = 0.275
OBJECT = 40
FIELDS = (0, 37.5, 53)  # object heights
SILICA = 1.56049116
WATER = 1.4368

ASPHERES = {  # K, A4 to A14
    3: (0, 5.70001135e-08, 9.76737496e-12, 8.19029831e-17, 8.8489322e-20, -1.7615685e-23, 1.45768927e-27),
    8: (0, -2.34985768e-08, 5.68067165e-12, -1.05424515e-15, 2.80117106e-19, -4.74649134e-23, 3.78500346e-27),
    14: (0, 4.54530065e-08, -2.99107441e-13, 2.61057788e-17, -2.36906603e-23, 2.4067924e-26, -9.43516736e-31),
    19: (0, 2.63529568e-07, -1.38048336e-11, 9.4723016e-16, -1.39516446e-19, 3.34855694e-23, -2.54330536e-27),
    28: (0, 8.72339285e-08, -5.87555973e-13, 3.69484334e-17, -8.29838683e-22, 2.81154546e-26, 1.10167667e-31),
    34: (0, -3.07715536e-08, 2.82667732e-12, -3.58560604e-15, 4.34984764e-19, -7.279143e-24, -1.84976566e-27),
    39: (0, 5.07196594e-08, 1.34564781e-12, -7.71337598e-17, -4.89233493e-21, 2.48728554e-25, -1.07698735e-30),
    45: (0, 2.1735687e-07, -3.86297236e-11, 4.28396866e-15, 3.30679772e-19, -1.45958266e-22, -4.83946076e-27),
    48: (0, 4.82747886e-09, -7.95248576e-12, 9.14513271e-16, -4.70224273e-20, -3.1982882e-25, 6.6642471e-29),
    56: (0, -8.46890011e-09, -8.66270386e-14, -2.0635962e-18, 7.65545904e-23, -3.32533536e-28, -2.6921034e-32),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 10, SILICA),
    (INF, 1, 1),
    (1188.659668, 21.46822252, SILICA),
    (-325.0555043, 1, 1),
    (155.6170068, 22.93493455, SILICA),
    (727.5368848, 18.17488923, 1),
    (-192.6460341, 14.99982861, SILICA),
    (273.8813649, 50.66551284, 1),
    (-77.02075169, 45.51634101, SILICA),
    (-114.6046491, 1, 1),
    (-109987.496, 40.29374493, SILICA),
    (-208.7613643, 1, 1),
    (312.0471137, 37.89677155, SILICA),
    (-391.3797162, 1, 1),
    (140.7924016, 38.27990576, SILICA),
    (595.0443289, 1, 1),
    (89.63671185, 32.20487685, SILICA),
    (111.6083468, 19.05422266, 1),
    (-429.3970843, 18.20965687, SILICA),
    (98.22607778, 50.23232518, 1),
    (-61.70330711, 11.99990443, SILICA),
    (1661.483398, 49.69152585, 1),
    (-344.8296657, 42.08524402, SILICA),
    (-107.6719099, 1, 1),
    (227.6512214, 37.73533394, SILICA),
    (-971.2940056, 1, 1),
    (2411.309899, 35.2310611, SILICA),
    (-172.4704939, 1, 1),
    (127.1992829, 35.97958503, SILICA),
    (590.6400035, 22.42016061, 1),
    (-1136.135889, 11.99985046, SILICA),
    (97.96584013, 33.04815098, 1),
    (-150.9556376, 11.99973732, SILICA),
    (119.446001, 28.70476687, 1),
    (-169.1016846, 30.81084407, SILICA),
    (-143.5569409, 1, 1),
    (6059.614308, 27.24063, SILICA),
    (-198.1522031, 1, 1),
    (237.2668703, 35.7445933, SILICA),
    (-432.8177982, 1, 1),
    (118.4625719, 35.48860086, SILICA),
    (685.595455, 33.01714784, 1),
    (428.9175801, 12, SILICA),
    (227.0442909, 20.50999754, 1),
    (-102.0675639, 10, SILICA),
    (101.5573487, 41.52513353, 1),
    (-59.06191836, 22.76852855, SILICA),
    (-1043.526546, 16.2904544, 1),
    (-178.9359077, 32.5557725, SILICA),
    (-106.364609, 1, 1),
    (-632.4351881, 39.07925288, SILICA),
    (-174.9870081, 1, 1),
    (2805.478185, 38.63664374, SILICA),
    (-294.4022208, 14, 1),
    (INF, -13, 1),  # stop
    (341.5155942, 41.97386768, SILICA),
    (-613.0126769, 1, 1),
    (186.2215736, 40.34355181, SILICA),
    (854.1074174, 0.999662417, 1),
    (118.2103526, 35.19025222, SILICA),
    (221.690972, 1, 1),
    (93.83936133, 85.99875242, SILICA),
    (INF, 1.99981835, WATER),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US7301707B2/library-1")
lens.surfaces.add(index=0, thickness=OBJECT)
for i, (radius, thickness, index) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "even_asphere",
            "conic": conic,
            "coefficients": [0.0, *terms],  # starts with r^2
        }
    lens.surfaces.add(
        index=i, radius=radius, thickness=thickness, is_stop=i == 55,
        material="air" if index == 1 else IdealMaterial(index), **extra,
    )  # fmt: skip
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("objectNA", NA)
lens.fields.set_type("object_height")
for height in FIELDS:
    lens.fields.add(y=height)
lens.wavelengths.add(WAVE, is_primary=True)
lens.ray_tracer.set_aiming("robust")

# Half diameter of the light: the largest ray height at each surface, over the pupil.
radius, turn = np.meshgrid(np.linspace(0, 1, 51), np.linspace(0, 2 * np.pi, 361))
px, py = (radius * np.cos(turn)).ravel(), (radius * np.sin(turn)).ravel()
half = np.zeros(len(ROWS) + 2)
for height in FIELDS:
    lens.trace_generic(0, height / FIELDS[-1], px, py, WAVE)
    r = np.hypot(np.asarray(lens.surfaces.x), np.asarray(lens.surfaces.y))
    half = np.fmax(half, np.nanmax(r, axis=1))
out = {f"h_{i}": float(half[i]) for i in range(1, len(ROWS) + 2)}

# The on-axis marginal ray: paraxial (y, u) and real, surface by surface.
y, u = (np.ravel(a) for a in lens.paraxial.marginal_ray())
lens.trace_generic(0, 0, 0, 1, WAVE)
ry, rz = (np.ravel(np.asarray(a)) for a in (lens.surfaces.y, lens.surfaces.z))
M, N = (np.ravel(np.asarray(a)) for a in (lens.surfaces.M, lens.surfaces.N))

# The intermediate image: the first place behind the object where the paraxial
# marginal ray crosses the axis in air.
s = next(i for i in range(1, len(ROWS)) if y[i] * y[i + 1] < 0 and ROWS[i - 1][2] == 1)
vertex = np.ravel(np.asarray(lens.surfaces.positions))
paraxial_focus = vertex[s] - y[s] / u[s]
real_focus = rz[s] - ry[s] * N[s] / M[s]
out["na_at_the_object"] = abs(float(M[0]))
out["na_at_the_image"] = WATER * abs(float(M[-2]))
out["magnification"] = abs(value(lens.paraxial.magnification()))
out["sa"] = abs(float(real_focus - paraxial_focus))
# Lateral magnification of an image in air: object slope over image slope.
out["magnification_to_intermediate_image"] = float(u[0] / u[s])
out["na_at_intermediate_image"] = abs(float(M[s]))
print(json.dumps(out))
