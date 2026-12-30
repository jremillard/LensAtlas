"""Wide angle projection television lens, 59.3 mm F/1.16, table V. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -4.387e-07, 3.231e-10, 1.228e-14, 2.045e-17, 3.842e-21, -2.393e-25),
    2: (0.01, -4.902e-07, -6.739e-10, 6.822e-13, -6.941e-17, -9.358e-21, 1.125e-22),
    3: (-0.1, 2.103e-06, 1.924e-10, 3.72e-14, 4.164e-18, -7.504e-20, -7.8e-23),
    4: (-0.1, 3.272e-06, 1.223e-09, 2.758e-13, -2.176e-16, -5.323e-20, -2.357e-22),
    5: (-1.0, 5.561e-07, 1.013e-11, 1.21e-13, -8.672e-17, 2.01e-21, 6.581e-24),
    6: (0.01, 1.745e-07, 4.263e-10, -8.047e-14, -8.637e-17, 1.253e-20, 7.957e-24),
    7: (0.01, -1.424e-06, -4.088e-10, 3.77e-14, 1.447e-17, -3.821e-21, -6.405e-24),
    8: (0.0, 1.481e-07, 8.845e-11, -3.592e-14, 9.401e-19, -1.344e-21, -4.806e-24),
    9: (-1.0, -1.133e-05, 1.062e-08, -2.544e-11, 1.775e-14, 8.784e-18, -1.615e-20),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (167.615, 6.243, 1.491),  # 1
    (61.571, 8.017, None),
    (169.241, 6.0, 1.491),
    (313.028, 36.937, None),
    (47.382, 26.0, 1.491),  # 5
    (-258.912, 1.8, None),
    (219.059, 15.6, 1.491),
    (-66.734, 36.124, None),
    (-37.402, 2.0, 1.491),
    (0.0, 9.354213, None),  # 10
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
