"""Camera lens, 6 elements, 2.1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 8.3853e-17, -7.5355e-12, 5.5724e-06),
    2: (0.0, -5.1615e-09, -1.5982e-11, -1.9701e-05),
    6: (0.0, -0.015704, -0.0035102, -0.012939),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (17.6663, 0.8, 1.5254),  # 1
    (2.7723, 6.0, None),
    (3.0653, 1.0, 1.58423),
    (7.2363, 1.5, None),
    (0.0, 1.37, None),  # 5
    (3884.1391, 0.7, 1.68893),
    (1.8, 1.5, 1.6935),
    (-2.5864, 0.5, None),
    (0.0, 0.8, 1.51633),
    (0.0, 0.5, None),  # 10
    (0.0, 0.7, 1.51633),
    (0.0, 1.194432, None),  # 12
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
