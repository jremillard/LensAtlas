"""US7301707B2/library-spherical: immersion projection lens with 31 spherical elements. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVE = 0.55
HEIGHTS = (0.0, 25.0, 37.5)
STOP = 20

SILICA = IdealMaterial(1.56049116)
WATER = IdealMaterial(1.3343209)

ROWS = [  # radius, thickness, material
    (INF, 10.0, SILICA),
    (INF, 1.0, "air"),
    (1188.659668, 21.46822252, SILICA),
    (-325.0555043, 1.0, "air"),
    (155.6170068, 22.93493455, SILICA),
    (727.5368848, 18.17488923, "air"),
    (-192.6460341, 14.99982861, SILICA),
    (273.8813649, 50.66551284, "air"),
    (-77.02075169, 45.51634101, SILICA),
    (-114.6046491, 1.0, "air"),
    (-109987.496, 40.29374493, SILICA),
    (-208.7613643, 1.0, "air"),
    (312.0471137, 37.89677155, SILICA),
    (-391.3797162, 1.0, "air"),
    (140.7924016, 38.27990576, SILICA),
    (595.0443289, 1.0, "air"),
    (89.63671185, 32.20487685, SILICA),
    (111.6083468, 19.05422266, "air"),
    (-429.3970843, 18.20965687, SILICA),
    (98.22607778, 50.23232518, "air"),  # stop
    (-61.70330711, 11.99990443, SILICA),
    (1661.483398, 49.69152585, "air"),
    (-344.8296657, 42.08524402, SILICA),
    (-107.6719099, 1.0, "air"),
    (227.6512214, 37.73533394, SILICA),
    (-971.2940056, 1.0, "air"),
    (2411.309899, 35.2310611, SILICA),
    (-172.4704939, 1.0, "air"),
    (127.1992829, 35.97958503, SILICA),
    (590.6400035, 22.42016061, "air"),
    (-1136.135889, 11.99985046, SILICA),
    (97.96584013, 33.04815098, "air"),
    (-150.9556376, 11.99973732, SILICA),
    (119.446001, 28.70476687, "air"),
    (-169.1016846, 30.81084407, SILICA),
    (-143.5569409, 1.0, "air"),
    (6059.614308, 27.24063, SILICA),
    (-198.1522031, 1.0, "air"),
    (237.2668703, 35.7445933, SILICA),
    (-432.8177982, 1.0, "air"),
    (118.4625719, 35.48860086, SILICA),
    (685.595455, 33.01714784, "air"),
    (428.9175801, 12.0, SILICA),
    (227.0442909, 20.50999754, "air"),
    (-102.0675639, 10.0, SILICA),
    (101.5573487, 41.52513353, "air"),
    (-59.06191836, 22.76852855, SILICA),
    (-1043.526546, 16.2904544, "air"),
    (-178.9359077, 32.5557725, SILICA),
    (-106.364609, 1.0, "air"),
    (-632.4351881, 39.07925288, SILICA),
    (-174.9870081, 1.0, "air"),
    (2805.478185, 38.63664374, SILICA),
    (-294.4022208, 1.0, "air"),
    (341.5155942, 41.97386768, SILICA),
    (-613.0126769, 1.0, "air"),
    (186.2215736, 40.34355181, SILICA),
    (854.1074174, 0.999662417, "air"),
    (118.2103526, 35.19025222, SILICA),
    (221.690972, 1.0, "air"),
    (93.83936133, 85.99875242, SILICA),
    (INF, 0.2114215785, WATER),
]


def value(x):
    return float(np.ravel(x)[0])


def build(object_distance):
    lens = Optic("US7301707B2/library-spherical")
    lens.surfaces.add(index=0, thickness=object_distance)
    for i, (radius, thickness, material) in enumerate(ROWS, start=1):
        lens.surfaces.add(
            index=i, radius=radius, thickness=thickness, material=material, is_stop=i == STOP
        )
    lens.surfaces.add(index=len(ROWS) + 1)
    lens.set_aperture("EPD", 750.0)
    if np.isinf(object_distance):
        lens.fields.set_type("angle")
        lens.fields.add(y=0)
    else:
        lens.fields.set_type("object_height")
        for height in HEIGHTS:
            lens.fields.add(y=height)
    lens.wavelengths.add(WAVE, is_primary=True)
    return lens


lens = build(40.0)


def largest():
    """Largest distance from the image center of the top and bottom edge rays."""
    px, py = np.zeros(2), np.array([1.0, -1.0])
    out = 0.0
    for height in HEIGHTS:
        lens.trace_generic(0, height / HEIGHTS[-1], px, py, WAVE)
        # The points on the image surface. The rays returned have already left the water, where
        # one of them is totally reflected.
        image = lens.surfaces[-1]
        out = max(out, float(np.max(np.hypot(np.ravel(image.x), np.ravel(image.y)))))
    return out


far = build(INF)
y, u = far.paraxial.marginal_ray()
# focal length in the water: height of the parallel ray over its final slope
out = {"zemax_f": abs(value(y[1]) / value(u[-2]))}
out["zemax_bf"] = -value(y[-1]) / value(u[-2])  # from the image surface
out["zemax_mag"] = abs(value(lens.paraxial.magnification()))
out["zemax_ih"] = largest()
print(json.dumps(out))
