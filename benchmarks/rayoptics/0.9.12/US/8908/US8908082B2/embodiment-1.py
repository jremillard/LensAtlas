"""Miniature camera lens, 4 elements, 3.09 mm, f/2.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    2: (-6.517444, -0.063014927, 0.94449566, -1.4331977, 1.2852829, -0.74990043, -1.1885159, 4.7457335, -5.2884874),
    3: (0.0, -0.046191443, 0.1784998, -0.33300021, 0.23738649, -1.0395206, 0.70133998, -1.5810265, 1.5869174),
    4: (0.0, 0.021063587, 0.08934341, 0.44378245, -0.25176008, -1.5961159, 0.37050351, 0.67537457, 1.6658424),
    5: (0.0, 0.0044956708, 0.46179536, -0.4367745, 0.47299708, 0.12735256, -0.80225627, -0.092956816, 1.2949321),
    6: (-11.000009, -0.063305135, 0.061890633, 0.028149357, -0.35088281, 0.047967919, 0.40704739, -0.16589558, -0.17628279),
    7: (-1.9966445, -0.11341495, 0.27203137, -0.42951375, 0.416134, -0.26018566, -0.082484474, 0.22402986, -0.027563368),
    8: (0.0, -0.42679854, 0.16266269, 0.01103882, -0.059141012, -0.085070054, 0.099051557, 0.028099261, -0.025942572),
    9: (-3.3720568, -0.55698891, 0.4396712, -0.12026013, -0.064890159, 0.055868206, -0.032334003, 0.020407702, -0.0056297501),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.12, None),  # 1
    (1.152, 0.415, 1.536228),
    (-13.063, 0.08, None),
    (-3.033, 0.327, 1.639891),
    (-7776.775, 0.48, None),  # 5
    (-2.511, 0.45, 1.536228),
    (-1.232, 0.633, None),
    (-6.468, 0.3, 1.536228),
    (1.194, 0.2, None),
    (0.0, 0.23, 1.518249),  # 10
    (0.0, 0.267, None),  # 11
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
