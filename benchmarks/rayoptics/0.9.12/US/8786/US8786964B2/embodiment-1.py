"""Miniature camera lens, 3 elements, 2.14 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.27501, -0.26574, 3.8086, -18.294, 15.695, -0.03125, 0.0, 0.0),
    3: (3.0, -0.13898, -1.3642, 20.832, -146.17, 6.4544e-07, 0.0, 0.0),
    4: (-19.468, -0.0018865, 1.0293, -28.485, 341.03, -1534.4, 0.0, 0.0),
    5: (-1.0, 0.36947, 2.3228, 4.6371, -11.036, 12.727, 0.0, 0.0),
    6: (-1.0, -0.99412, 0.23263, 2.5712, -8.0468, -64.098, 61.239, 431.97),
    7: (-6.4419, -0.25102, 0.071398, -0.13453, 0.089886, -0.034187, -0.030221, 0.019014),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.097, None),  # 1
    (0.717, 0.357, 1.544),
    (-47.081, 0.112, None),
    (-2.04, 0.269, 1.65),
    (24.027, 0.236, None),  # 5
    (-28.927, 0.893, 1.544),
    (3.281, 0.2, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.21, None),  # 9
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
