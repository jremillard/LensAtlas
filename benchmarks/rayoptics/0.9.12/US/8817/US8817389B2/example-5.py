"""Miniature camera lens, 4 elements, 4.21 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.21472, -0.0070134, 0.033523, -0.16331, 0.21611, -0.18981, 0.0, 0.0),
    2: (13.365, -0.13245, 0.12273, -0.075352, -0.12271, 0.080174, 0.0, 0.0),
    4: (20.0, -0.0027741, 0.22929, -0.18507, -0.063417, 0.16503, 0.0, 0.0),
    5: (-5.057, 0.15294, 0.21296, -0.33739, 0.42148, -0.15564, 0.0, 0.0),
    6: (-0.80936, -0.04148, -0.18101, 0.39674, -0.54309, 0.55613, -0.30714, 0.049077),
    7: (-2.5573, -0.16444, 0.032789, -0.0035037, 0.035609, 0.00014681, -0.017004, 0.0046559),
    8: (-20.0, -0.064761, 0.029318, -0.0046741, -0.0019021, 0.00016523, 0.00011377, -1.1852e-05),
    9: (-13.381, -0.056728, 0.018387, -0.0058367, 0.0010848, -0.00011383, 2.3914e-06, 2.1022e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.396, 0.541, 1.544),  # 1
    (12.987, 0.012, None),
    (0.0, 0.054, None),
    (-21.882, 0.24, 1.64),
    (5.468, 0.982, None),  # 5
    (-1.327, 0.488, 1.544),
    (-0.938, 0.03, None),
    (-96.154, 0.983, 1.544),
    (2.053, 0.8, None),
    (0.0, 0.3, 1.517),  # 10
    (0.0, 0.423, None),  # 11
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
