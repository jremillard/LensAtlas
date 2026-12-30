"""Miniature camera lens, 5 elements, 3.72 mm, f/2.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-15.63885, -0.1571795, 2.229746, -2.367106, -20.47251, 104.8437, -219.2118, 202.5451, -69.42787, 83.89134, -39.91605, -254.2067, -8.712927, 640.7738, -437.4259),
    2: (-101.0, -0.07850574, 0.3190489, -0.1267273, -12.95154, 68.01582, -151.9093, 151.6062, -72.9338, 184.1524, -495.9179, 656.9947, -651.6114, 531.9677, -212.6815),
    3: (-93.92256, 0.1816737, -1.947707, 3.331859, 7.867763, -37.0193, 51.34192, -27.47003, 30.93389, -58.49588, -18.89948, 87.49518, 37.70174, -132.2544, 56.97091),
    4: (-101.0, 0.04308325, -0.5042551, 0.9355293, 1.678187, -5.12262, 3.836224, 7.695644, -21.68611, 14.03785, 19.7902, -41.47564, 41.65118, -34.67111, 13.76523),
    5: (-101.0, -0.08265094, 0.6037482, -3.833091, 9.562601, -9.901735, -10.66193, 56.14411, -84.71261, 61.88279, -51.86951, 82.78482, -51.27923, -17.65214, 19.10882),
    6: (10.40381, 0.002392398, -0.3487196, 0.1759578, -1.332396, 4.730914, -3.348577, -10.54603, 19.64807, -0.3175571, -26.26537, 33.51179, -33.70855, 27.08468, -9.256046),
    7: (-25.54887, -0.1602442, 0.2938048, -2.1282, 0.1922885, 14.98302, -34.64697, 23.50946, 7.69462, -1.665224, -35.30232, 47.95516, -35.90393, 19.55421, -5.262806),
    8: (-11.08568, -0.4494693, 0.07692473, -0.1034737, 0.06904038, -0.3022171, 0.4677113, -0.04029204, -0.2982957, 0.1030203, 0.114588, -0.05028235, -0.02984062, 0.01868935, -0.002246168),
    9: (-16.91019, -0.09865774, -1.261542, 0.1430241, 2.135406, -0.6472551, -1.337207, 0.411329, 0.5809389, -0.17092, -0.2161681, 0.1279318, -0.01256136, -0.005410106, 0.001054335),
    10: (-5.286904, 0.0731708, -1.470577, 1.190541, 1.783061, -3.202818, 1.694272, -0.2540488, -0.01035656, 0.005728781, -0.03740086, 0.01746853, 0.004839641, -0.004186958, 0.0006562776),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.2079, 0.4195, 1.533914),  # 1
    (-205.2238, 0.1, None),
    (-2.53, 0.3499, 1.633506),
    (146.5792, 0.1291, None),
    (2.9486, 0.3998, 1.533914),  # 5
    (9.1632, 0.6884, None),
    (6.0401, 0.4999, 1.533914),
    (0.9589, 0.0999, None),
    (1.0794, 0.3998, 1.533914),
    (1.5411, 0.4, None),  # 10
    (0.0, 0.1, 1.51633),
    (0.0, 0.286394, None),  # 12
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
