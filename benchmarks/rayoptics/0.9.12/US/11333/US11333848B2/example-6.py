"""Miniature camera lens, 4 elements, 3.66 mm, f/2.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.12082, -0.0063568, 0.019451, -0.029149, -0.095615, 0.14288, -0.045464, -0.076204),
    3: (78.465, -0.050949, -0.0016001, -0.93645, 1.9573, -1.8095, 0.63756, 0.049656),
    4: (25.602, 0.081926, -0.013533, -0.72169, 1.4126, -0.88551, -0.21335, 0.47073),
    5: (-70.75, 0.16711, 0.093835, -0.54193, 1.5461, -1.99, 1.0878, 0.022125),
    6: (4.3352, -0.0042282, -0.083668, 0.14161, -0.03219, -0.097599, 0.12699, -0.017275),
    7: (-0.47909, -0.0037054, -0.0068611, 0.017063, -0.026626, 0.024413, -0.0070053, 0.00048607),
    8: (-171.69, -0.3303, 0.20147, -0.066771, 0.013536, -0.0015456, 8.084e-05, -8.3555e-07),
    9: (-8.4659, -0.1464, 0.072826, -0.024643, 0.005215, -0.00063951, 3.4039e-05, 8.3461e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.232, None),  # 1
    (1.395, 0.714, 1.54),
    (11.958, 0.08, None),
    (-9.218, 0.271, 1.66),
    (18.27, 0.48, None),  # 5
    (-2.111, 0.786, 1.54),
    (-1.279, 0.616, None),
    (3.69, 0.32, 1.54),
    (1.126, 0.396, None),
    (0.0, 0.21, 1.52),  # 10
    (0.0, 0.427, None),  # 11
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
