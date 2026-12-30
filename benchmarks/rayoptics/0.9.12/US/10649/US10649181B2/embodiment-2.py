"""Miniature camera lens, 6 elements, 4.164 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.45313, -0.013293108, 0.004710955, -0.013387598, 0.01364468, -0.009430183, 0.00315505, -0.000899612),
    2: (0.11789, -0.026355114, -0.004587888, 0.001007746, -0.003299726, -0.008053195, 0.007757445, -0.004504099),
    3: (-9.229, 0.023458932, -0.045142797, -0.003543865, 0.035360151, -0.064096254, 0.030746891, -0.005801525),
    4: (20.531, -0.051287129, -0.053741852, -0.025668409, 0.057579222, -0.076973153, 0.033022058, -0.001231274),
    5: (0.0, -0.086392143, -0.042230277, -0.052605162, -0.004412841, 0.027065103, 0.003564449, -0.002235752),
    6: (0.0, -0.059915065, 0.083687186, -0.21223282, 0.22510687, -0.11838921, 0.024482585, 0.001075558),
    7: (4.7877, -0.028201762, 0.035460897, 0.06702367, -0.057178361, -0.01148695, 0.021843341, -0.004269337),
    8: (-0.40058, 0.016425957, -0.070277388, 0.091581808, -0.0476889, 0.008557139, 0.000573269, 0.000382769),
    9: (-5.7257, 0.0137565, -0.1875459, 0.36383212, -0.43640489, 0.30353108, -0.11027941, 0.016113198),
    10: (-3.8603, -0.13969898, 0.23870986, -0.25786338, 0.17254374, -0.064684854, 0.0125, -0.000981),
    11: (-8.571, -0.13969898, 0.023509451, -0.001292343, -0.000267502, 1.25e-05, 6.82e-06, -7.01e-07),
    12: (-5.3574, -0.094200298, 0.016896523, -0.002959814, 0.000311208, -1.74e-05, 4.46e-07, -1.14e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.859, 0.395, 1.6553),  # 1
    (2.249, 0.144, None),
    (2.554, 0.459, 1.514),
    (6.035, 0.251, None),
    (16.839, 0.294, 1.6022),  # 5
    (16.729, 0.226, None),
    (-3.284, 0.55, 1.7057),
    (-1.718, 0.079, None),
    (-1.486, 0.293, 1.6506),
    (-3.68, 0.295, None),  # 10
    (1.623, 0.797, 1.71),
    (1.610572, 0.765, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.748, None),  # 14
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
