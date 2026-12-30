"""Miniature camera lens, 4 elements, 2.964 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.12, 0.013, 0.0266, 0.151, -0.154, -0.205, 2.63, -3.72, 3.33, 2.59),
    4: (16.3, 0.032, 0.271, -0.996, 1.63, -2.38, 71.2, -3.52, -41.3, -528.0),
    5: (10.4, -0.411, 0.307, -4.63, 9.15, -4.59, -71.4, -25.1, -65.2, -188.0),
    8: (-36000.0, -0.0372, -0.136, 0.0558, 0.00295, -0.0145, -0.00484, 0.00432, 0.00228, -0.00137),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.808, 0.489, 1.5071),  # 1
    (0.0, 0.3, 1.6492),
    (0.0, 0.08, 1.5737),
    (2.301, 0.373, None),
    (-1.948, 0.1, 1.5071),  # 5
    (0.0, 0.695, 1.6492),
    (0.0, 0.68, 1.5071),
    (18.783, 0.463, None),  # 8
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
