"""Miniature camera lens, 6 elements, 3.966 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.44679, -0.017065373, 0.00560866, -0.012189906, 0.012873564, -0.010146545, 0.002961871, -0.000474458),
    2: (0.20045, -0.030851337, -0.002620374, 0.006167964, -0.00318741, -0.01409912, 0.008095381, -0.0013635),
    3: (-7.3923, 0.00397757, -0.041898159, 0.004093773, 0.035611499, -0.073329804, 0.032478211, -0.002848081),
    4: (10.731, -0.053338848, -0.034055255, -0.038093609, 0.058919045, -0.067712198, 0.027418049, -0.001586218),
    5: (-624050.0, -0.076328364, -0.038476621, -0.06296892, -0.008144922, 0.028335177, 0.004048542, -0.001921836),
    6: (15489.0, -0.056239188, 0.036913632, -0.14130833, 0.15285362, -0.087024958, 0.021011508, -9.962e-05),
    7: (3.1773, -0.045989351, 0.057572366, 0.078546009, -0.056155537, -0.012181788, 0.020409725, -0.004467725),
    8: (-0.34359, 0.017629915, -0.035616404, 0.060908764, -0.037151685, 0.017895711, -0.002951099, -3.64591e-05),
    9: (-7.0199, 0.02218295, -0.20002816, 0.36188294, -0.43023355, 0.30196586, -0.11163558, 0.016767186),
    10: (-11.801, -0.15901181, 0.23710253, -0.25793409, 0.17127768, -0.063740415, 0.0124, -0.000986),
    11: (-13.129, -0.15901181, 0.031236768, -0.002266057, -0.000271613, 1.44e-05, 7.66e-06, -7.22e-07),
    12: (-6.5177, -0.10649673, 0.016622511, -0.002963044, 0.000318852, -1.77e-05, 4.01e-07, -5.82e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.799, 0.345, 1.6547),  # 1
    (2.22, 0.157, None),
    (2.723, 0.426, 1.514),
    (5.724, 0.314, None),
    (162.738, 0.201, 2.0936),  # 5
    (162.633, 0.28, None),
    (-2.797, 0.497, 2.0067),
    (-1.547, 0.086, None),
    (-1.632, 0.248, 1.614),
    (-12.197, 0.318, None),  # 10
    (1.758, 0.812, 1.5082),
    (2.066151, 0.766, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.745, None),  # 14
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
