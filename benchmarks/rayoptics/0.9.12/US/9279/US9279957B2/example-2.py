"""Miniature camera lens, 5 elements, 4.23 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-3.8039625, 0.32419356, -0.15263307, 0.17557493, -0.040496896, -0.019482308, 0.033120131),
    3: (-2.8439549, 0.067036389, 0.063669727, -0.17213129, 0.19725783, -0.354805, 0.32643492),
    4: (-10.8171198, 0.15166971, 0.0089169351, 0.13902602, -0.71105789, 0.80972407, -0.023243392),
    5: (6.1695083, 0.11110231, 0.21270293, 0.005790757, -0.34191808, 0.31246773, 2.209492),
    6: (-5.7791782, -0.10704893, -0.043433343, 0.21641744, -0.26261512, -0.56542589, 0.0),
    7: (-10.2275791, -0.041792103, -0.036285513, 0.13643041, -0.054657167, 0.0010719305, 0.0),
    8: (-0.59653102, 0.022771633, 0.045548573, -0.15725047, 0.20386033, -0.099158165, 0.025065669),
    9: (-3.0251511, 0.047820241, 0.053515218, -0.077167322, 0.039134775, -0.0092206177, 0.00070112394),
    10: (-10.9984367, -0.070612037, 0.035601421, -0.010770954, 0.0021452429, -0.00024378785, 1.1627667e-05),
    11: (-10.9999986, -0.084541891, 0.034821211, -0.010955812, 0.0021033674, -0.00021903636, 9.4020312e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.329, None),  # 1
    (1.13267, 0.598, 1.5434),
    (261.35856, 0.058, None),
    (-24.28652, 0.2, 1.63551),
    (3.08695, 0.249, None),  # 5
    (-4.71522, 0.71, 1.63551),
    (-5.40306, 0.277, None),
    (-1.4692, 0.342, 1.5434),
    (-1.36496, 0.558, None),
    (31.17972, 0.312, 1.5434),  # 10
    (2.22683, 0.5, None),
    (0.0, 0.3, 1.5168),
    (0.0, 0.299, None),  # 13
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
