"""Miniature camera lens, 6 elements, 4.439 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.27959, 0.0040231, 0.0067026, -0.030338, -2.1444e-05, 0.0063824, 0.018449, -0.025665),
    2: (132.11, -0.11638, 0.1201, -0.045469, -0.052764, 0.0081911, 0.018625, -0.01017),
    3: (54.28, -0.13949, 0.19491, -0.065021, -0.038726, -0.0013055, 0.015698, 0.00047173),
    4: (4.8595, -0.057717, 0.10055, -0.030172, 0.0059569, -0.028337, 0.052118, -0.026301),
    5: (0.0, -0.10762, -0.018981, -0.0094855, -0.021024, 0.050514, 0.0050887, -0.007104),
    6: (-5.6896, -0.087026, -0.033485, 0.010429, 0.018292, -0.011256, 0.004764, 0.0019431),
    7: (-104.15, -0.1097, 0.076186, -0.012382, -0.0015683, 0.0013886, -0.0014194, 0.00030746),
    8: (-141.9, -0.1118, 0.060513, -0.0022447, -0.002334, -0.00031233, 0.00012931, 3.024e-06),
    9: (-4.6012, -0.065164, 0.0044634, 0.00010445, -0.00097313, 0.00059229, -0.00018911, 2.2656e-05),
    10: (0.0, 0.023954, -0.029799, 0.0091089, -0.001555, 0.00017148, -1.5417e-05, 7.7199e-07),
    11: (-1.8335, 0.020645, -0.015844, 0.0058113, -0.00099054, 8.9633e-05, -4.2272e-06, 8.3204e-08),
    12: (-5.251, 0.0070971, -0.0080487, 0.0026524, -0.00051374, 5.2471e-05, -2.6792e-06, 5.8379e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.685, 0.564, 1.5439),  # 1
    (15.427, 0.062, None),
    (8.644, 0.311, 1.6448),
    (3.026, 0.438, None),
    (-24.145, 0.307, 1.713),  # 5
    (-6.652, 0.322, None),
    (-5.566, 0.433, 1.6355),
    (-15.675, 0.371, None),
    (2.831, 0.691, 1.5352),
    (-13.133, 0.635, None),  # 10
    (-1.363, 0.268, 1.713),
    (-6.314, 0.35, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.14, None),  # 14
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
