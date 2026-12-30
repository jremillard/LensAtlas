"""Wide-angle lens, 10 elements, 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4
    2: (-1.0, 1.5574e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (453.027, 9.783, 1.63246),  # 1
    (59.783, 46.196, None),
    (351.331, 54.348, 1.80411),
    (68.542, 43.478, 1.59507),
    (-1142.44, 0.543, None),  # 5
    (137.125, 65.217, 1.60717),
    (0.0, 11.96, None),
    (-434.445, 21.739, 1.58913),
    (-55.435, 8.152, 1.80218),
    (-107.065, 13.315, None),  # 10
    (763.587, 22.283, 1.54739),
    (-114.098, 6.522, 1.80384),
    (258.109, 9.783, None),
    (-282.179, 16.304, 1.62041),
    (-100.419, 0.543, None),  # 15
    (2717.39, 15.217, 1.62041),
    (-203.516, 205.125, None),  # 17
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
