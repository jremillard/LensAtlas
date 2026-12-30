"""Miniature camera lens, 6 elements, 2.58 mm, f/1.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.6275789, 0.014640986, 0.059300996, -0.25187072, 0.36177829, -0.340305, 0.0, 0.0),
    2: (-5296.2037, 0.039323888, -0.10304791, 0.23234668, -0.33178812, 0.15290457, 0.0, 0.0),
    4: (18349.351, 0.14229148, 0.16565813, -0.22902569, -0.10521253, 0.52009408, 0.0, 0.0),
    5: (2.3333336, 0.14503673, 0.36415707, 0.22370859, -2.2100181, 4.3039687, 0.0, 0.0),
    6: (74.39922, -0.1267412, -0.13939008, 0.52953548, -0.8237595, -1.040459, 0.0, 0.0),
    7: (167.10447, -0.24654925, -0.2069658, 0.16851837, -0.62640501, -0.46181512, 0.0, 0.0),
    8: (2694.7336, -0.42629012, -0.30658608, 0.28965749, 0.022115683, -1.3626875, 0.0, 0.0),
    9: (6284.7739, -0.37807613, -0.14471208, 0.11059731, 0.13934657, -0.32662906, 0.0, 0.0),
    10: (-231383.52, -0.14478526, -0.27036942, 1.5849683, -5.4621138, 9.1851889, -7.504186, 1.7532352),
    11: (-5.2366085, -0.18044968, 0.0053365827, 0.59169021, -0.59293, -0.17229556, 0.36189509, -0.10251526),
    12: (-3.5873029, -0.56761133, 0.74176164, -0.71844951, 0.25738528, 0.064023468, 0.071957771, -0.08076851),
    13: (-12.73541, -0.28586637, 0.36214723, -0.31745292, 0.16965181, -0.062153231, 0.014870886, -0.0016527253),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.1765, 0.3074, 1.544),  # 1
    (26.7079, 0.0677, None),
    (0.0, 0.0725, None),
    (98.6028, 0.1703, 1.65),
    (2.4715, 0.1212, None),  # 5
    (6.2334, 0.4998, 1.544),
    (-9.8182, 0.0939, None),
    (42.4789, 0.1701, 1.65),
    (82.5221, 0.1849, None),
    (77.7306, 0.4606, 1.544),  # 10
    (-0.9204, 0.1943, None),
    (-1.5462, 0.2361, 1.544),
    (1.1808, 0.25, None),
    (0.0, 0.25, 1.517),
    (0.0, 0.2004, None),  # 15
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[12:-1])
print(json.dumps(out))
