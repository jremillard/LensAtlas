"""Miniature camera lens, 9 elements, 7.351 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.37  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (41.62173, 5.696825e-05, -3.948685e-07, 1.064376e-09, -1.046427e-12),
    2: (-0.4456479, 0.0001533973, 6.5873e-07, -7.40512e-08, 3.612675e-10),
    4: (3.50862, 2.998711e-05, -7.122507e-07, -9.327143e-09, 3.900179e-11),
    5: (-2.181717, 0.0001454477, -1.991189e-06, 1.672638e-09, 5.44145e-11),
    6: (0.3278148, -9.184153e-05, 1.346556e-06, -2.570461e-08, 2.865578e-10),
    7: (-19.31871, -0.000253277, 1.885319e-06, -1.364221e-08, 9.765145e-12),
    8: (44.38016, -0.0003969781, -6.172439e-06, 9.317159e-08, 1.926038e-11),
    9: (-0.6952504, -0.0005102723, 2.582546e-06, -2.330575e-08, 1.666311e-10),
    10: (-5.144362, -5.520288e-05, -2.833263e-07, 5.426657e-08, -2.058989e-10),
    11: (-25.29828, -0.0003640385, -6.991748e-07, 1.280869e-07, -2.559769e-10),
    12: (-2.733105, 3.819645e-05, -2.690161e-06, -4.230006e-09, 8.178203e-10),
    13: (-50.0, -0.000359574, -1.287528e-06, -2.006667e-09, 1.297532e-09),
    14: (-50.0, -0.0002634817, -3.126289e-06, 1.783224e-08, 6.8441e-10),
    15: (-15.54674, 0.000242033, -4.577104e-07, -1.103309e-07, 2.551532e-09),
    16: (-5.190028, -0.001007866, -6.233402e-06, 3.841973e-08, 2.049076e-09),
    17: (-8.32018, -0.0009167006, -6.252415e-06, 9.001111e-08, 1.889218e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (130.6954904, 8.6, 1.544),  # 1
    (6.568941867, 16.614, None),
    (0.0, -1.315, None),
    (22.94517365, 4.294, 1.544),
    (-16.77705805, 0.05, None),  # 5
    (13.44795534, 3.884, 1.515),
    (20.13686684, 3.66, None),
    (-55.39944223, 1.62, 1.661),
    (11.5711111, 0.171, None),
    (10.77965569, 5.315, 1.544),  # 10
    (-23.5686615, 0.05, None),
    (12.08398012, 4.171, 1.544),
    (97.50158878, 0.05, None),
    (10.30872998, 0.692, 1.661),
    (6.165671024, 2.175, None),  # 15
    (5.723746497, 1.923, 1.544),
    (7.168238668, 1.0, None),
    (0.0, 0.2, 1.517),
    (0.0, 1.836, None),
    (0.0, 0.01, None),  # 20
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
