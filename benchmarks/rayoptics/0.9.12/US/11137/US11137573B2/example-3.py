"""Dot projector lens, 3 lenses, 3.56 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (49.6518, 0.81772, 0.19586, -1.269, 4.482, -8.6822, 12.18, -7.676),
    2: (-17.3605, 0.48126, 0.18981, -1.3418, 8.9492, -42.799, 119.81, -155.6),
    3: (-1.348, 0.080382, -3.3871, 2.0978, 1.9198, -95.609, 341.26, -701.4),
    4: (-5.0963, 0.25353, -0.97331, 1.0812, 1.7342, -8.0399, 12.775, -7.2752),
    5: (48.901, -0.01508, -0.05473, 0.097142, -0.11644, 0.088297, -0.03615, 0.006059),
    6: (-2.1235, -0.07982, 0.00612, -0.00587, 0.003227, -0.00482, 0.002827, -0.0006),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (8.7964, 0.4769, 1.49),  # 1
    (-2.6464, 0.5683, None),
    (-0.5054, 0.3, 1.53),
    (-1.2815, 0.6815, None),
    (11.8828, 0.9234, 1.53),  # 5
    (-1.3944, 0.05, None),
    (0.0, 500.0, None),  # 7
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
