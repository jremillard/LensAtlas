"""Wide-angle lens, 7 elements, 4.41 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 0.04822204, -0.03047816, 0.02806135, -0.0177489, 0.007075938, -0.001683214, 0.000214443, -1.11418e-05, 0.0),
    2: (0.0, 0.1238152, -0.1242797, 0.1511784, -0.1417169, 0.09049165, -0.03770518, 0.009718197, -0.001400959, 8.642418e-05),
    3: (0.0, -0.0924696, 0.03785001, -0.02447287, -0.008751071, 0.01092771, -0.002111448, 0.0, 0.0, 0.0),
    4: (0.0, -0.2138569, 0.2906004, -0.5812192, 0.90634, -0.9938439, 0.6899794, -0.2672481, 0.04437563, 0.0),
    6: (0.0, -0.004597134, -0.0460411, 0.1045818, -0.2001016, 0.2319291, -0.1619545, 0.06111053, -0.009166654, 0.0),
    7: (1.123803, -0.01459368, -0.08007266, 0.1791244, -0.250925, 0.1955692, -0.08034718, 0.01357131, 0.0, 0.0),
    8: (0.0, -0.248721, 0.5870906, -0.9195702, 0.9830679, -0.668781, 0.2912141, -0.07904081, 0.01220902, -0.0008194976),
    9: (0.0, -0.196419, 0.3265758, -0.4849883, 0.4597789, -0.2667196, 0.09759917, -0.02223709, 0.00289909, -0.0001657501),
    10: (0.0, 0.2233087, -0.3004585, 0.2628373, -0.1710114, 0.08039827, -0.02589738, 0.005361293, -0.000640928, 3.3511e-05),
    11: (0.0, 0.09595804, -0.01260447, -0.01135636, 0.0009863176, 0.003272355, -0.001501589, 0.0002884396, -2.66298e-05, 9.737072e-07),
    12: (-12.49258, 0.02015835, -0.06718249, 0.05351071, -0.03100505, 0.01155688, -0.0026427, 0.0003626125, -2.761952e-05, 9.000774e-07),
    13: (-12.03034, -0.03041018, 0.00117258, -0.001225331, 0.0005205389, -7.275631e-05, 2.310448e-06, 4.116208e-07, -4.446417e-08, 1.344553e-09),
    14: (0.0, -0.1667037, 0.08932001, -0.02674738, 0.004938191, -0.0005781293, 4.308751e-05, -1.984479e-06, 5.155971e-08, -5.784314e-10),
    15: (0.0, -0.1026345, 0.04066956, -0.009501114, 0.001382461, -0.0001314158, 8.168719e-06, -3.202712e-07, 7.2075e-09, -7.13847e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-12.74477, 0.5015, 1.544),  # 1
    (-4.3246, 0.015, None),
    (2.1593, 0.2813, 1.671),
    (1.8116, 0.3074, None),
    (0.0, 0.2442, None),  # 5
    (7.4741, 0.7412, 1.535),
    (-3.2203, 0.7507, None),
    (-1.7795, 0.35, 1.671),
    (-5.0587, 0.015, None),
    (-9.7959, 0.6622, 1.544),  # 10
    (-2.7143, 0.1024, None),
    (1.7978, 0.6743, 1.671),
    (1.7958, 0.5613, None),
    (73.2503, 0.7, 1.535),
    (4.3238, 0.3, None),  # 15
    (0.0, 0.21, 1.517),
    (0.0, 0.4656, None),  # 17
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
