"""Miniature camera lens, 6 elements, 3.622 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.076761, 0.010229, 0.022383, -0.038862, -0.0020169, 0.10701, -0.0853, 0.0),
    3: (0.0, -0.029831, 0.1451, -0.16046, 0.030742, 0.086662, -0.060718, 0.0),
    4: (-51.921, -0.065735, 0.08081, 0.044865, -0.17856, 0.072563, 0.033107, 0.0),
    5: (-5.8498, -0.00052191, 0.019194, 0.16754, -0.28341, 0.18596, -0.018621, 0.0),
    6: (0.0, -0.012069, -0.046806, -0.0002196, 0.064009, 0.0026372, -0.0011167, 0.0),
    7: (-27.869, -0.043722, -0.073604, 0.01686, 0.0016843, 0.021119, 0.0050337, 0.0),
    8: (0.0, -0.10246, -0.10239, 0.06449, -0.045496, 0.031394, 0.066668, -0.048446),
    9: (11.768, -0.14653, -0.023802, 0.026779, 0.031569, -0.011502, -0.00083019, 0.00074691),
    10: (-10.578, -0.076059, -0.034854, 0.097574, -0.047492, -0.00090779, 0.0042697, -0.0027309),
    11: (-0.43806, 0.074517, -0.05056, 0.0276, 0.0093154, -0.0043944, -0.0036443, 0.0012491),
    12: (-5.3651, -0.17089, 0.091628, -0.065902, 0.038512, -0.012223, 0.0019075, -0.00011509),
    13: (-4.3753, -0.085291, 0.029505, -0.013583, 0.0044673, -0.00090805, 0.0001019, -4.6967e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.229, None),  # 1
    (1.651, 0.467, 1.535),
    (-23.502, 0.045, None),
    (3.323, 0.25, 1.636),
    (1.535, 0.335, None),  # 5
    (-8.835, 0.351, 1.535),
    (-3.774, 0.103, None),
    (-6.426, 0.295, 1.535),
    (-5.741, 0.156, None),
    (-1.579, 0.362, 1.636),  # 10
    (-1.629, 0.03, None),
    (2.528, 0.7, 1.535),
    (2.763, 0.293, None),
    (0.0, 0.21, 1.517),
    (0.0, 1.198, None),  # 15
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
