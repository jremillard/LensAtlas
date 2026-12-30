"""Dot projector lens, 4 lenses, 4.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.7619, 0.80505, -4.6397, 22.41, -57.501, 60.022, 13.993, -56.479),
    2: (32.9459, 0.40667, -5.2418, 43.291, -244.89, 766.53, -1237.5, 807.25),
    3: (2.2313, -0.06241, -35.615, 851.55, -12697.0, 100810.0, -367190.0, 491090.0),
    4: (3.166, 0.56913, -24.765, 903.22, -19548.0, 230170.0, -1386900.0, 3400800.0),
    5: (-1.4757, -0.11151, 3.6489, -67.726, 675.78, -3545.8, 9259.8, -9255.9),
    6: (-0.2478, -0.13269, 5.7543, -73.179, 414.21, -1176.9, 1581.1, -754.35),
    7: (3.5218, -0.02358, 2.2522, -27.978, 148.27, -393.51, 509.08, -253.4),
    8: (0.1311, 0.013259, -0.1876, 1.5473, -6.4581, 14.063, -15.225, 6.4491),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.8636, 0.5569, 1.63),  # 1
    (7.4739, 0.5059, None),
    (-0.8767, 0.22, 1.63),
    (0.9064, 0.5288, None),
    (-0.9557, 0.3593, 1.53),  # 5
    (-0.8464, 0.03, None),
    (-1.822, 0.6193, 1.75),
    (-1.1131, -0.2412, None),
    (0.0, 0.0, None),  # 9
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
