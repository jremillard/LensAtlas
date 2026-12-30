"""Very fast lens for television cameras, 8 elements, 6.2 mm, f/0.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -0.00011048, -5.9261e-07, -6.2026e-10, -6.073e-11),
    14: (0.0, -1.0222e-05, 9.5822e-08, -2.2265e-09, 1.2981e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (56.594, 2.0, 1.804),  # 1
    (11.115, 2.3, None),
    (15.508, 2.0, 1.59015),
    (11.516, 2.46, None),
    (44.149, 4.67, 1.84666),  # 5
    (-27.734, 0.1, None),
    (15.177, 3.63, 1.84666),
    (8.706, 18.83, None),
    (-116.515, 6.24, 1.7725),
    (-19.825, 0.1, None),  # 10
    (56.922, 1.5, 1.84666),
    (12.677, 9.11, 1.741),
    (-65.032, 0.1, None),
    (13.69, 5.37, 1.6691),
    (78.206, 5.58, None),  # 15
    (0.0, 6.0, 1.49782),
    (0.0, 0.0003148573, None),  # 17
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
