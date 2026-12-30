"""Miniature camera lens, 6 elements, 8.95 mm, f/1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.46  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, -0.00035315, -0.00017103, 0.00019367, -0.00015995, 8.1125e-05, -2.7411e-05, 6.4557e-06, -1.0856e-06, 1.3136e-07),
    2: (0.0, 0.0079614, -0.0015846, -0.0027058, 0.002559, -0.0012255, 0.00038475, -8.5077e-05, 1.3623e-05, -1.5913e-06),
    3: (0.0, 0.014359, -0.00056948, -0.0064978, 0.0054779, -0.0024973, 0.0007345, -0.00014615, 1.9791e-05, -1.7761e-06),
    4: (0.0, 0.010994, 0.016489, -0.027598, 0.015977, -0.0019107, -0.002975, 0.0021469, -0.00076052, 0.00016885),
    5: (0.0, 0.0021658, 0.018187, -0.024803, 0.011776, 0.0015705, -0.0049838, 0.0029827, -0.0010127, 0.00022386),
    6: (0.0, -0.00022589, 0.0025097, -0.0035959, 0.0041689, -0.0038375, 0.0025985, -0.0012769, 0.00045625, -0.00011839),
    7: (0.0, -0.025459, 0.0058131, -0.0031613, 0.0033959, -0.0044471, 0.0047211, -0.0035497, 0.001863, -0.00068526),
    8: (0.0, -0.036364, 0.0073405, -0.0076255, 0.013076, -0.019975, 0.021709, -0.016104, 0.0079694, -0.0025014),
    9: (0.0, -0.014541, 0.0013653, -0.018313, 0.061125, -0.13081, 0.18696, -0.18573, 0.13102, -0.066098),
    10: (0.0, -0.025699, 0.011101, -0.0037115, -0.0013364, 0.0039193, -0.0044506, 0.0033975, -0.0018368, 0.00070534),
    11: (0.0, -0.047707, 0.019837, 0.0052231, -0.02249, 0.030313, -0.026535, 0.016284, -0.0071552, 0.0022605),
    12: (0.0, -0.046566, 0.018514, -0.0075236, -0.00035913, 0.0052407, -0.0056939, 0.0035108, -0.0014265, 0.0003988),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.6672, 2.0406, 1.54),  # 1
    (12.5185, 0.2593, None),
    (5.4171, 0.5317, 1.68),
    (3.5511, 0.0462, None),
    (3.3657, 1.7339, 1.54),  # 5
    (22.4772, 0.6187, None),
    (4.056, 0.5031, 1.67),
    (2.1625, 1.3746, None),
    (-99.22, 1.2, 1.68),
    (-4.429, 0.3919, None),  # 10
    (-18.9102, 1.1417, 1.68),
    (5.4364, 0.3771, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.2911, None),  # 14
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
