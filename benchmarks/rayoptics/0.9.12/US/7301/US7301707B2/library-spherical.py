"""US7301707B2/library-spherical: immersion projection lens with 31 spherical elements. RayOptics 0.9.12."""

import json
import math

import numpy as np
from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

WVL = 550.0
EPD = 750.0
OBJECT = 40.0
HEIGHTS = (0.0, 25.0, 37.5)
STOP = 20

SILICA = ConstantIndex(1.56049116, "SILICA")
WATER = ConstantIndex(1.3343209, "WATER")

ROWS = [  # radius (0 is flat), thickness, material
    (0.0, 10.0, SILICA),
    (0.0, 1.0, None),
    (1188.659668, 21.46822252, SILICA),
    (-325.0555043, 1.0, None),
    (155.6170068, 22.93493455, SILICA),
    (727.5368848, 18.17488923, None),
    (-192.6460341, 14.99982861, SILICA),
    (273.8813649, 50.66551284, None),
    (-77.02075169, 45.51634101, SILICA),
    (-114.6046491, 1.0, None),
    (-109987.496, 40.29374493, SILICA),
    (-208.7613643, 1.0, None),
    (312.0471137, 37.89677155, SILICA),
    (-391.3797162, 1.0, None),
    (140.7924016, 38.27990576, SILICA),
    (595.0443289, 1.0, None),
    (89.63671185, 32.20487685, SILICA),
    (111.6083468, 19.05422266, None),
    (-429.3970843, 18.20965687, SILICA),
    (98.22607778, 50.23232518, None),  # stop
    (-61.70330711, 11.99990443, SILICA),
    (1661.483398, 49.69152585, None),
    (-344.8296657, 42.08524402, SILICA),
    (-107.6719099, 1.0, None),
    (227.6512214, 37.73533394, SILICA),
    (-971.2940056, 1.0, None),
    (2411.309899, 35.2310611, SILICA),
    (-172.4704939, 1.0, None),
    (127.1992829, 35.97958503, SILICA),
    (590.6400035, 22.42016061, None),
    (-1136.135889, 11.99985046, SILICA),
    (97.96584013, 33.04815098, None),
    (-150.9556376, 11.99973732, SILICA),
    (119.446001, 28.70476687, None),
    (-169.1016846, 30.81084407, SILICA),
    (-143.5569409, 1.0, None),
    (6059.614308, 27.24063, SILICA),
    (-198.1522031, 1.0, None),
    (237.2668703, 35.7445933, SILICA),
    (-432.8177982, 1.0, None),
    (118.4625719, 35.48860086, SILICA),
    (685.595455, 33.01714784, None),
    (428.9175801, 12.0, SILICA),
    (227.0442909, 20.50999754, None),
    (-102.0675639, 10.0, SILICA),
    (101.5573487, 41.52513353, None),
    (-59.06191836, 22.76852855, SILICA),
    (-1043.526546, 16.2904544, None),
    (-178.9359077, 32.5557725, SILICA),
    (-106.364609, 1.0, None),
    (-632.4351881, 39.07925288, SILICA),
    (-174.9870081, 1.0, None),
    (2805.478185, 38.63664374, SILICA),
    (-294.4022208, 1.0, None),
    (341.5155942, 41.97386768, SILICA),
    (-613.0126769, 1.0, None),
    (186.2215736, 40.34355181, SILICA),
    (854.1074174, 0.999662417, None),
    (118.2103526, 35.19025222, SILICA),
    (221.690972, 1.0, None),
    (93.83936133, 85.99875242, SILICA),
    (0.0, 0.2114215785, WATER),
]


def build(object_distance):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "height"], value=HEIGHTS[-1], flds=list(HEIGHTS))
    osp["wvls"] = WvlSpec([(WVL, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = object_distance
    for i, (radius, thickness, material) in enumerate(ROWS, start=1):
        sm.add_surface([radius, thickness, *([material] if material else [])])
        if i == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


lens = build(OBJECT)
first_order = lens["analysis_results"]["parax_data"].fod


def largest():
    """Largest distance from the image center of the top and bottom edge rays of the pupil."""
    out = 0.0
    for height in HEIGHTS:
        for edge in (EPD / 2, -EPD / 2):
            direction = np.array([0.0, edge - height, OBJECT + first_order.enp_dist])
            direction /= np.linalg.norm(direction)
            start = np.array([0.0, height, 0.0])
            ray, _, _ = trace.trace(lens["seq_model"], start, direction, WVL)
            out = max(out, math.hypot(*ray[-1][0][:2]))
    return out


far = build(1e10)["analysis_results"]["parax_data"].fod
out = {"zemax_f": abs(float(far.efl))}
out["zemax_bf"] = float(far.bfl) - ROWS[-1][1]  # from the image surface
out["zemax_mag"] = abs(float(first_order.m))
out["zemax_ih"] = largest()
print(json.dumps(out))
