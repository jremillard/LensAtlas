"""US7301707B2/library-1: immersion projection objective at 193 nm, NA 1.1. RayOptics 0.9.12."""

import json
import math

import numpy as np
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

WAVELENGTH = 193.0
FIELDS = (0.0, 37.5, 53.0)  # object heights
OBJECT = 40.0
NA = 0.275
STOP = 55

SILICA = 1.56049116
WATER = 1.4368

ROWS = [  # radius (0 is flat), thickness, index (None is air), then A4 to A14 (K is 0)
    (0.0, 10.0, SILICA),
    (0.0, 1.0, None),
    (1188.659668, 21.46822252, SILICA, 5.70001135e-08, 9.76737496e-12, 8.19029831e-17, 8.8489322e-20, -1.7615685e-23, 1.45768927e-27),
    (-325.0555043, 1.0, None),
    (155.6170068, 22.93493455, SILICA),
    (727.5368848, 18.17488923, None),
    (-192.6460341, 14.99982861, SILICA),
    (273.8813649, 50.66551284, None, -2.34985768e-08, 5.68067165e-12, -1.05424515e-15, 2.80117106e-19, -4.74649134e-23, 3.78500346e-27),
    (-77.02075169, 45.51634101, SILICA),
    (-114.6046491, 1.0, None),
    (-109987.496, 40.29374493, SILICA),
    (-208.7613643, 1.0, None),
    (312.0471137, 37.89677155, SILICA),
    (-391.3797162, 1.0, None, 4.54530065e-08, -2.99107441e-13, 2.61057788e-17, -2.36906603e-23, 2.4067924e-26, -9.43516736e-31),
    (140.7924016, 38.27990576, SILICA),
    (595.0443289, 1.0, None),
    (89.63671185, 32.20487685, SILICA),
    (111.6083468, 19.05422266, None),
    (-429.3970843, 18.20965687, SILICA, 2.63529568e-07, -1.38048336e-11, 9.4723016e-16, -1.39516446e-19, 3.34855694e-23, -2.54330536e-27),
    (98.22607778, 50.23232518, None),
    (-61.70330711, 11.99990443, SILICA),
    (1661.483398, 49.69152585, None),
    (-344.8296657, 42.08524402, SILICA),
    (-107.6719099, 1.0, None),
    (227.6512214, 37.73533394, SILICA),
    (-971.2940056, 1.0, None),
    (2411.309899, 35.2310611, SILICA),
    (-172.4704939, 1.0, None, 8.72339285e-08, -5.87555973e-13, 3.69484334e-17, -8.29838683e-22, 2.81154546e-26, 1.10167667e-31),
    (127.1992829, 35.97958503, SILICA),
    (590.6400035, 22.42016061, None),
    (-1136.135889, 11.99985046, SILICA),
    (97.96584013, 33.04815098, None),
    (-150.9556376, 11.99973732, SILICA),
    (119.446001, 28.70476687, None, -3.07715536e-08, 2.82667732e-12, -3.58560604e-15, 4.34984764e-19, -7.279143e-24, -1.84976566e-27),
    (-169.1016846, 30.81084407, SILICA),
    (-143.5569409, 1.0, None),
    (6059.614308, 27.24063, SILICA),
    (-198.1522031, 1.0, None),
    (237.2668703, 35.7445933, SILICA, 5.07196594e-08, 1.34564781e-12, -7.71337598e-17, -4.89233493e-21, 2.48728554e-25, -1.07698735e-30),
    (-432.8177982, 1.0, None),
    (118.4625719, 35.48860086, SILICA),
    (685.595455, 33.01714784, None),
    (428.9175801, 12.0, SILICA),
    (227.0442909, 20.50999754, None),
    (-102.0675639, 10.0, SILICA, 2.1735687e-07, -3.86297236e-11, 4.28396866e-15, 3.30679772e-19, -1.45958266e-22, -4.83946076e-27),
    (101.5573487, 41.52513353, None),
    (-59.06191836, 22.76852855, SILICA),
    (-1043.526546, 16.2904544, None, 4.82747886e-09, -7.95248576e-12, 9.14513271e-16, -4.70224273e-20, -3.1982882e-25, 6.6642471e-29),
    (-178.9359077, 32.5557725, SILICA),
    (-106.364609, 1.0, None),
    (-632.4351881, 39.07925288, SILICA),
    (-174.9870081, 1.0, None),
    (2805.478185, 38.63664374, SILICA),
    (-294.4022208, 14.0, None),
    (0.0, -13.0, None),
    (341.5155942, 41.97386768, SILICA, -8.46890011e-09, -8.66270386e-14, -2.0635962e-18, 7.65545904e-23, -3.32533536e-28, -2.6921034e-32),
    (-613.0126769, 1.0, None),
    (186.2215736, 40.34355181, SILICA),
    (854.1074174, 0.999662417, None),
    (118.2103526, 35.19025222, SILICA),
    (221.690972, 1.0, None),
    (93.83936133, 85.99875242, SILICA),
    (0.0, 1.99981835, WATER),
]  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=20.0)
osp["fov"] = FieldSpec(osp, key=["object", "height"], value=max(FIELDS), flds=list(FIELDS))
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = OBJECT
for number, (radius, thickness, index, *terms) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness] if index is None else [radius, thickness, index])
    if number == STOP:
        sm.set_stop()
    if terms:
        sm.ifcs[sm.cur_surface].profile = EvenPolynomial(r=radius, coefs=[0.0, *terms])
opm.update_model()

parax = opm["analysis_results"]["parax_data"]
fod, ax = parax.fod, parax.ax_ray
slope = math.tan(math.asin(NA))

def shoot(height, t, wavelength=WAVELENGTH):
    """Ray from the object point with slopes t."""
    direction = np.array([t[0], t[1], 1.0]) / math.sqrt(1 + t @ t)
    return trace.trace(sm, np.array([0.0, height, 0.0]), direction, wavelength)[0]


def aim(height, target, guess):
    """Newton iteration for the slopes of the ray through `target` on the stop."""
    t = guess.copy()
    for _ in range(40):
        ray = shoot(height, t)
        miss = ray[STOP][0][:2] - target
        if np.abs(miss).max() < 1e-8:
            return ray, t
        columns = [(shoot(height, t + step)[STOP][0][:2] - target - miss) / 1e-7 for step in 1e-7 * np.eye(2)]
        t = t - np.linalg.solve(np.column_stack(columns), miss)
    raise RuntimeError("ray not aimed")


# The stop has the height of the real edge ray of the axial point.
stop_radius = abs(shoot(0.0, np.array([0.0, slope]))[STOP][0][1])
largest = np.zeros(len(ROWS) + 2)  # by surface number
chief = np.zeros(2)
previous_height = 0.0
for height in FIELDS:
    for h in np.linspace(previous_height, height, 11):
        _, chief = aim(h, np.zeros(2), chief)
    previous_height = height
    for angle in (0.0, math.pi / 2, -math.pi / 2):  # side, top and bottom of the stop
        t, step = chief, np.zeros(2)
        for i, r in enumerate(np.linspace(0.0, 1.0, 21)):
            p = np.array([r * math.cos(angle), r * math.sin(angle)])
            ray, new = aim(height, p * stop_radius, t + step)
            if i:
                step = new - t
            t = new
            if r not in (0.0, 1.0):  # only the chief ray and the edge ray count
                continue
            for number in range(1, len(ROWS) + 2):
                largest[number] = max(largest[number], math.hypot(*ray[number][0][:2]))

# Axial marginal ray, and the intermediate image where the paraxial ray first crosses the axis.
marginal, t = aim(0.0, np.array([0.0, stop_radius]), np.array([0.0, slope]))
space = next(i for i in range(1, len(ROWS)) if ax[i][0] * ax[i + 1][0] < 0)
index = ROWS[space - 1][2] or 1.0
point, direction = marginal[space][0], marginal[space][1]
real_focus = point[2] - point[1] * direction[2] / direction[1]
paraxial_focus = -ax[space][0] / ax[space][1]

out = {f"h_{number}": largest[number] for number in range(1, len(ROWS) + 2)}
out.update({
    "na_at_the_object": abs(marginal[0][1][1]),
    "na_at_the_image": WATER * abs(marginal[len(ROWS)][1][1]),
    "magnification": fod.m,
    "sa": abs(real_focus - paraxial_focus),
    "magnification_to_intermediate_image": ax[0][1] / (index * ax[space][1]),
    "na_at_intermediate_image": NA / abs(ax[0][1] / (index * ax[space][1])),  # paraxial
})
print(json.dumps(out))
