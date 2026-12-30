"""Miniature camera lens, 6 elements, 5.49 mm, f/2.97. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.391, -0.0070236, 0.0024557, -0.0061468, 0.0021808, 0.0034521, -0.0055193, 0.0031648, -0.00085052, 7.9033e-05),
    2: (-99.0, 0.010768, 0.025227, -0.065737, 0.11039, -0.13083, 0.099515, -0.046122, 0.011836, -0.0012867),
    3: (-99.0, 0.032327, 0.033901, -0.10412, 0.17176, -0.19254, 0.1442, -0.067835, 0.018093, -0.0020671),
    4: (22.4862, 0.037735, 0.026122, -0.099504, 0.16005, -0.12535, 0.016863, 0.050039, -0.036475, 0.0082156),
    5: (-7.8511, -0.086773, 0.0676, -0.19538, 0.35884, -0.49311, 0.44653, -0.24936, 0.07674, -0.0096181),
    6: (-7.7992, -0.096557, 0.080589, -0.12978, 0.13736, -0.11629, 0.069989, -0.026985, 0.0060332, -0.00054187),
    7: (9.218, -0.11406, 0.076236, -0.064473, 0.076129, -0.073733, 0.044076, -0.014929, 0.0026305, -0.00018736),
    8: (36.0462, -0.11203, 0.047827, -0.02289, 0.018027, -0.013443, 0.0068201, -0.0020159, 0.00030893, -1.8959e-05),
    9: (-95.1875, -0.013114, -0.029654, 0.024984, -0.015425, 0.0065377, -0.0018542, 0.00033501, -3.3917e-05, 1.4363e-06),
    10: (-27.2155, -0.048798, 0.013849, -0.0022167, -0.00044772, 0.00047899, -0.00013121, 1.5627e-05, -7.4997e-07, 6.8827e-09),
    11: (-18.7079, -0.22482, 0.10535, -0.02873, 0.0053527, -0.000695, 6.144e-05, -3.5061e-06, 1.161e-07, -1.6922e-09),
    12: (-9.497, -0.090465, 0.036207, -0.0099055, 0.0019504, -0.00027816, 2.7524e-05, -1.7669e-06, 6.5535e-08, -1.0568e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.9715, 0.9566, 1.55),  # 1
    (-100.0, 0.0939, None),
    (-8.2162, 0.2601, 1.67),
    (7.4322, 0.444, None),
    (5.1925, 0.2532, 1.62),  # 5
    (4.97, 0.3011, None),
    (13.5081, 0.32, 1.67),
    (13.1457, 0.5224, None),
    (12.0856, 0.5277, 1.55),
    (-4.0003, 0.7788, None),  # 10
    (15.462, 0.5, 1.54),
    (1.7666, 0.7061, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.2254, None),  # 14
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
