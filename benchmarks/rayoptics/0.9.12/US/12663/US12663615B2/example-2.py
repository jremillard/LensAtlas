"""Camera lens, 6 elements, 15 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.75  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.67258, 1.5128e-05, -1.5868e-05, -1.0719e-06, -4.0847e-08, -1.5147e-09, -2.8803e-11, 4.5059e-12, -9.5468e-13, 2.5397e-14),
    2: (-99.0, 0.00022191, -7.7041e-06, -9.8215e-07, -9.5109e-08, -4.2905e-09, -1.9582e-10, -2.7803e-11, 1.8389e-12, 1.6251e-13),
    3: (97.498, -6.5288e-05, 1.6242e-05, -9.0232e-07, -1.28e-07, -1.3036e-08, -8.6113e-10, -3.7076e-11, 3.6135e-13, 3.2132e-13),
    4: (0.0, -0.0011672, -5.8934e-05, 2.7014e-07, 1.9644e-07, -1.227e-08, -4.2051e-09, -7.5074e-10, -5.5324e-11, 1.1687e-11),
    5: (0.0, -0.00055861, -4.6455e-05, -1.8291e-08, 3.587e-07, 2.9772e-08, 6.5213e-09, 5.2618e-10, 2.0863e-11, -1.7045e-11),
    6: (-0.07552, -0.00081068, -2.2661e-05, -1.9193e-06, 2.5331e-08, 1.9633e-07, 4.5778e-08, 4.1697e-09, -1.7698e-10, -2.1568e-10),
    7: (0.26498, -0.00099991, 8.299e-05, 1.3755e-05, 4.8742e-06, 5.884e-07, 6.6712e-08, 6.4327e-09, 2.0057e-10, -3.2966e-10),
    8: (-0.92638, -0.00036957, 7.668e-05, 3.2877e-05, 6.5958e-06, 4.2469e-07, 5.1166e-08, 5.9823e-09, 4.6032e-11, -1.1904e-10),
    9: (-2.5736, -0.0019038, -6.8259e-05, -3.0848e-06, -4.1405e-06, -6.8348e-07, -3.2432e-08, 4.1342e-09, 1.9997e-09, -1.4404e-10),
    10: (1.0281, -0.0013893, 0.00020829, -3.7592e-05, -6.7933e-06, 2.3833e-07, 6.8499e-09, -4.1045e-09, 2.2852e-09, -1.1245e-10),
    11: (-8.3714, -0.0040396, -0.00011804, 1.1598e-05, 4.8391e-07, -1.5465e-08, -3.7533e-09, 1.3933e-14, -3.0871e-12, 8.2208e-13),
    12: (-5.0382, -0.0046693, 1.7996e-05, 7.6129e-06, 1.3341e-08, -2.4877e-08, -9.9716e-10, 1.9553e-10, -1.107e-11, 2.8425e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.9489607, 2.0, 1.537),  # 1
    (-556.8638, 0.05, None),
    (35.489609, 0.65, 1.646),
    (4.8058549, 1.5, None),
    (4.0957987, 0.722, 1.679),  # 5
    (4.4080644, 0.3, None),
    (4.9340121, 0.614, 1.537),
    (6.8575524, 0.5, None),
    (6.794379, 0.775, 1.646),
    (7.0017622, 3.797, None),  # 10
    (5.0156608, 0.8, 1.537),
    (4.0457338, 3.0, None),
    (0.0, 0.21, 1.519),
    (0.0, 0.813, None),  # 14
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
