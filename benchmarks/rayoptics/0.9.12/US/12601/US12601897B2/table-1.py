"""Miniature camera lens, 5 elements, 3.78 mm, f/1.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.3874, 0.0030886, -0.0032859, -0.001364, -0.00028364, -0.00010861, -4.7285e-06, -2.1176e-05, 1.2084e-07, -1.0423e-05),
    2: (38.1635, -0.086043, 0.0024348, -0.0047951, -0.00027836, -0.00045626, -0.0001455, -5.8825e-05, -1.6703e-05, 5.8773e-06),
    3: (-19.8493, -0.035597, 0.016848, -0.0050426, -0.00077764, -0.0010068, -0.00044227, -0.00018328, -5.9111e-05, -7.146e-06),
    4: (1.9431, -0.022021, 0.012977, 0.0012002, 0.00082815, 0.00015226, -8.963e-06, -3.3809e-05, -3.1739e-05, -1.1254e-05),
    5: (49.487, -0.10264, 0.00048769, 0.0041815, 0.0021028, 0.00054344, 4.1051e-05, -0.00011415, -6.889e-05, -4.0711e-05),
    6: (-96.7211, -0.12998, -0.005652, 0.0041977, 0.0017941, 0.0008787, 0.00033539, 0.00017081, 5.3812e-05, 3.2668e-05),
    7: (17.9717, -0.1116, -0.046644, -0.0053834, -0.0020646, -0.00051351, -0.00040547, -0.00014991, -0.00012518, -2.6182e-05),
    8: (8.6317, -0.094714, -0.010467, 0.0040816, 0.013085, -0.0042482, 0.0019968, -0.00034085, -4.8897e-05, 0.00015076),
    9: (-15.593, -1.1356, 0.36295, -0.05561, 0.02992, -0.024731, 0.00781, -0.0017662, 0.0041692, 0.0013557),
    10: (-5.4976, -1.5139, 0.096701, -0.06062, 0.040822, 0.0090176, 0.016595, 0.0044027, 0.0022218, 0.00022552),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.5618, 0.6421, 1.55),  # 1
    (7.2943, 0.0592, None),
    (4.6811, 0.254, 1.67),
    (2.5512, 0.2486, None),
    (7.1895, 0.4482, 1.55),  # 5
    (-8.8436, 0.5209, None),
    (-5.2357, 0.8266, 1.67),
    (-5.5875, 0.0598, None),
    (2.685, 0.675, 1.54),
    (1.2822, 0.3748, None),  # 10
    (0.0, 0.21, 1.52),
    (0.0, 0.294, None),  # 12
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
