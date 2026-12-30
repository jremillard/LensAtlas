"""Camera lens, 8 elements, 12.3 mm, f/0.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent
EPD = 0.62  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, -8.5653e-06, -1.7691e-07, 1.769e-09, -1.7354e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (18.706, 3.76, 1.847),  # 1
    (80.543, 0.1, None),
    (35.124, 2.25, 1.4875),
    (7.7, 3.23, None),
    (-52.624, 3.34, 1.847),  # 5
    (-16.644, 1.26, None),
    (-10.517, 1.5, 1.83337),
    (-46.334, 4.34, None),
    (-24.549, 1.5, 1.847),
    (20.449, 8.72, 1.804),  # 10
    (-17.571, 0.1, None),
    (24.372, 7.49, 1.63569),
    (-38.638, 0.11, None),
    (18.969, 6.49, 1.6691),
    (39.925, 5.73, None),  # 15
    (0.0, 6.0, 1.49782),
    (0.0, -0.009616768, None),  # 17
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
