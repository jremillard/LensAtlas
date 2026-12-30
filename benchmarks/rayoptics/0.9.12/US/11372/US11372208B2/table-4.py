"""Miniature camera lens, 5 elements, 5.48 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-8.9918, 0.4205, -0.73219, 1.6805, -3.2484, 4.7493, -4.7776, 3.0649, -1.1108, 0.17075),
    2: (-37.3832, -0.016798, 0.10165, -0.55495, 2.2228, -5.5595, 8.7348, -8.4115, 4.5437, -1.0592),
    3: (-4.4405, 0.016283, 0.053669, 0.47048, -2.487, 6.4952, -10.364, 10.001, -5.3293, 1.1883),
    4: (-17.1255, 0.047864, 0.24123, -0.41962, 0.8744, -0.2865, -3.4161, 8.6059, -8.6053, 3.3036),
    5: (99.0, -0.15759, 0.11379, -0.063794, 0.70193, -2.4291, 4.6734, -5.2284, 3.1336, -0.77553),
    6: (52.758, -0.14668, 0.30739, -0.97818, 3.0271, -5.8956, 7.3616, -5.7081, 2.4895, -0.4663),
    7: (-12.9952, -0.14538, 0.00010646, 0.032207, -0.039778, 0.037602, -0.020688, 0.0062202, -0.0009402, 5.42048e-05),
    8: (-4.8637, -0.093019, 0.016767, 0.0020125, -0.00092111, -0.0019679, 0.0016298, -0.00053021, 8.1029e-05, -4.8272e-06),
    9: (3.2472, -0.061503, 0.031835, -0.007263, -0.0022901, 0.0018182, -0.000459, 5.4936e-05, -2.7631e-06, 1.9396e-08),
    10: (-28.0129, -0.068956, 0.026831, -0.0098077, 0.0049309, -0.0021351, 0.00056256, -8.4676e-05, 6.805e-06, -2.2856e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.393, 0.6708, 1.55),  # 1
    (9.7726, 0.2194, None),
    (-5.2246, 0.23, 1.64),
    (8.4882, 0.4425, None),
    (-16.9108, 0.2442, 1.67),  # 5
    (-12.0792, 1.0002, None),
    (3.2997, 0.3812, 1.55),
    (1.809, 0.2706, None),
    (7.7906, 0.6292, 1.64),
    (9.875, 0.332, None),  # 10
    (0.0, 0.3, 1.52),
    (0.0, 0.59, None),  # 12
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
