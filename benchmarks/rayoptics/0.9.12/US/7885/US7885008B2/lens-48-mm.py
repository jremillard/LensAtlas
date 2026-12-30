"""Cinema projection lens, 48 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    14: (0.0, 5e-08, -1.5e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (120.648, 7.55, 1.7552),  # 1
    (91.484, 10.0, None),
    (313.438, 6.0, 1.4339),
    (74.331, 25.0, None),
    (-1689.208, 6.0, 1.4339),  # 5
    (72.538, 37.0, None),
    (-346.584, 25.0, 1.4875),
    (-77.586, 16.377, None),
    (45.62, 5.3, 1.4339),
    (45.62, 5.0, None),  # 10
    (64.828, 7.45, 1.5584),
    (155.028, 25.757, None),
    (82.972, 5.72, 1.4339),
    (31.829, 72.88, None),
    (460.206, 20.57, 1.5691),  # 15
    (-41.253, 17.34, 1.6134),
    (-66.405, 9.269, None),
    (-1689.208, 4.94, 1.6134),
    (53.566, 4.95, None),
    (61.547, 11.7, 1.4339),  # 20
    (-160.546, 0.12, None),
    (102.632, 7.7, 1.4339),
    (-638.036, 12.0, None),
    (0.0, 116.5, 1.5168),
    (0.0, 3.0, 1.5085),  # 25
    (0.0, 4.7819, None),  # 26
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
