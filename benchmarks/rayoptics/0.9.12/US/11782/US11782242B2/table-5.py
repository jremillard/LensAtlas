"""Miniature camera lens, 8 elements, 6.64 mm, f/1.73. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.33  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0132, 0.00051292, 0.00044603, -0.00076095, 0.00094688, -0.00069795, 0.0003135, -8.4261e-05, 1.2425e-05, -7.8012e-07),
    2: (7.6455, -0.0056335, 0.0024872, 0.0012071, -0.0028972, 0.0023481, -0.0010841, 0.00029575, -4.4327e-05, 2.8113e-06),
    3: (0.8075, -0.025326, 0.010815, 0.00023647, -0.0047995, 0.0044733, -0.0022827, 0.00069123, -0.00011555, 8.206e-06),
    4: (0.1515, -0.020405, 0.010249, -0.001321, -0.00059998, -0.00050323, 0.0012566, -0.00081052, 0.00023676, -2.6932e-05),
    5: (-29.8677, 0.0011735, -0.005837, 0.014116, -0.020971, 0.019013, -0.010486, 0.0034917, -0.00064039, 4.9953e-05),
    6: (99.0, -0.0037594, -0.0021243, 0.0005331, -0.00078545, 0.0010417, -0.00085956, 0.00046268, -0.00013051, 1.4727e-05),
    7: (47.5405, -0.0075795, -0.014161, 0.022159, -0.03064, 0.025305, -0.013155, 0.0041488, -0.00071379, 4.9274e-05),
    8: (9.3699, 0.0029239, -0.062418, 0.079588, -0.066445, 0.035952, -0.012804, 0.0029353, -0.00039521, 2.3744e-05),
    9: (-34.4981, 0.0043863, -0.079288, 0.080683, -0.050028, 0.019589, -0.0047332, 0.00067515, -5.0568e-05, 1.4263e-06),
    10: (-29.4825, 0.0035739, -0.044858, 0.037281, -0.019311, 0.0065582, -0.0014349, 0.00019342, -1.4354e-05, 4.3615e-07),
    11: (-99.0, -0.0084502, 0.0007032, -0.00049251, 0.00039195, -0.00019933, 5.1897e-05, -7.663e-06, 6.244e-07, -2.1539e-08),
    12: (99.0, -0.044186, 0.014689, -0.0045014, 0.0013756, -0.00032765, 4.9515e-05, -4.2704e-06, 1.8584e-07, -2.9756e-09),
    13: (-11.2195, 0.005621, -0.0067797, 0.0017687, -0.0004557, 8.7738e-05, -1.1397e-05, 9.3806e-07, -4.2958e-08, 8.1851e-10),
    14: (-99.0, 0.024848, -0.008379, 0.0010626, -5.9914e-05, -3.3812e-06, 9.6077e-07, -7.8323e-08, 2.9578e-09, -4.3581e-11),
    15: (-2.4427, -0.0091119, 0.00087905, 0.00017877, -3.6596e-05, 2.9783e-06, -1.3598e-07, 3.6548e-09, -5.4228e-11, 3.4343e-13),
    16: (0.0464, -0.0224, 0.0036766, -0.00052183, 5.2495e-05, -3.5446e-06, 1.54e-07, -4.0989e-09, 6.0855e-11, -3.8796e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.8196, 0.9018, 1.55),  # 1
    (13.5541, 0.2183, None),
    (5.6379, 0.2685, 1.68),
    (3.4597, 0.3112, None),
    (12.0742, 0.3796, 1.55),  # 5
    (36.9529, 0.3371, None),
    (-13.0223, 0.5719, 1.57),
    (-13.8634, 0.1141, None),
    (31.0464, 0.3, 1.68),
    (23.6901, 0.508, None),  # 10
    (136.2181, 0.4302, 1.57),
    (-104.9822, 0.5079, None),
    (3.7096, 0.695, 1.55),
    (187.8586, 0.9754, None),
    (-3.5809, 0.5102, 1.54),  # 15
    (6.3477, 0.1807, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.64, None),  # 18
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
