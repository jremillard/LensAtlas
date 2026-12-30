"""Telephoto lens, 3 elements, 27.5 mm, f/3.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (79.9829, 0.002232, 0.0005851, -0.00018398, 3.0833e-05, -3.5575e-06, 2.6401e-07, -1.1763e-08, 2.8675e-10, -2.9497e-12),
    2: (87.6556, 0.0029556, 0.00064668, -0.00019549, 3.3455e-05, -3.9939e-06, 3.0985e-07, -1.4626e-08, 3.8627e-10, -4.4442e-12),
    6: (-1.1705, 0.0047735, 0.00013814, -0.00011915, 1.9149e-05, -1.7254e-06, 9.2408e-08, -2.7768e-09, 4.1044e-11, -2.0168e-13),
    7: (-4.3213, -0.0030512, 0.0010173, -0.00020903, 2.6911e-05, -2.2766e-06, 1.2405e-07, -4.1265e-09, 7.5882e-11, -5.852e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-38.6435, 0.3, 1.546),  # 1
    (-43.4856, 1.7757, None),
    (0.0, 0.7804, None),
    (-12.5242, 1.3734, 1.642),
    (-5.9793, 0.7705, None),  # 5
    (-3.2305, 0.3, 1.666),
    (-3.7364, 6.8432, None),
    (0.0, 0.21, 1.517),
    (0.0, 21.364272, None),  # 9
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
