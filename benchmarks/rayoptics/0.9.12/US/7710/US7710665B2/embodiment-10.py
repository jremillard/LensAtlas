"""Miniature camera lens, 5 elements, 5.698 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-2.1837373, -0.0034599332, -0.00092030773, -0.00043287816, 6.8456761e-05, 0.0, 0.0),
    2: (1.7727113, 0.00041786073, -0.00070292578, -9.7292662e-05, -3.2420736e-05, 0.0, 0.0),
    6: (-7.265882, -0.0068887015, 0.001318604, -0.0017219797, 0.0014899909, -0.000209438, 0.0),
    7: (-4.7012515, -0.071574614, 0.028612791, -0.0069651667, 0.00080293395, 4.5481481e-05, 0.0),
    8: (-321.50306, -0.043283651, 0.0024446464, 0.004663148, -0.0018592828, 0.00029223668, -1.6353144e-05),
    9: (-7.5054482, -0.029501822, 0.0054686216, -0.00069626921, 4.1786279e-05, -1.0303821e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.658, 1.4, 1.583),  # 1
    (-5.642, 0.06, None),
    (-77.82, 1.05, 1.697),
    (-3.066, 0.58, 1.62),
    (4.093, 0.51, None),  # 5
    (-9.292, 1.5, 1.53),
    (-1.226, 0.1, None),
    (-6.536, 0.92, 1.544),
    (1.752, 1.0, None),
    (0.0, 0.145, 1.5168),  # 10
    (0.0, 0.7, None),  # 11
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
