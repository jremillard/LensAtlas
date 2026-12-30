"""Miniature camera lens, 6 elements, 6.71 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.34  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.0268, 0.00646, -0.00585, 0.0173, -0.0135, 0.00613, 0.0, 0.0),
    2: (0.0, 0.0587, -0.063, 0.106, -0.0714, 0.0167, 0.000214, 0.0),
    3: (112.0, 0.0398, -0.0286, 0.0859, -0.065, 0.0159, 0.00215, 0.0),
    4: (0.531, 0.0661, -0.308, 2.1, -6.2, 10.3, -8.83, 3.18),
    5: (-56700.0, 0.0032, 0.00494, 0.00544, 0.00016, -0.00495, 7.18e-12, 0.0),
    6: (-76000.0, -0.00115, 0.00533, 0.000777, -0.0107, -5.52e-11, -8.41e-12, 0.0),
    8: (0.0, -0.297, 0.0201, 0.107, 0.0419, -0.411, 0.525, -0.219),
    9: (-11.6, -0.229, 0.114, -0.0168, -0.00146, 0.0107, -0.00513, 0.0),
    10: (4.83, -0.00854, -0.0211, -0.00286, 0.00164, 0.000709, -0.000164, 0.0),
    11: (-44.1, -0.0199, -0.00558, -0.00148, 0.00041, 4.42e-05, -1.9e-05, 0.0),
    12: (-72.1, -0.0759, 0.0626, -0.0285, 0.00754, -0.00115, 9.52e-05, -3.37e-06),
    13: (-1.29e+26, -0.136, 0.077, -0.0235, 0.00392, -0.000325, 1.02e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.429, 0.805, 1.534),  # 1
    (35.806, 0.03, None),
    (13.624, 0.19, 1.658),
    (2.72, 0.314, None),
    (51.725, 0.225, 1.534),  # 5
    (67.112, 0.244, None),
    (0.0, 0.782, None),
    (22.346, 0.19, 1.551),
    (3.513, 1.221, None),
    (-5.152, 0.19, 1.547),  # 10
    (7.129, 0.069, None),
    (9.218, 0.759, 1.658),
    (130.445, 0.03, None),
    (0.0, 0.11, 1.517),
    (0.0, 0.47, None),  # 15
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
