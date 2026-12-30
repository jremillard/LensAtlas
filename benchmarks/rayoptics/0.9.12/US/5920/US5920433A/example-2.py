"""Camera lens, 10 elements, 22.8 mm, f/1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (3.26228, 2.85154e-06, -8.77607e-10, 4.09913e-13, -7.20761e-17),
    16: (0.164084, -4.66136e-06, 8.37664e-11, -3.683e-12, 2.39132e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (118.829, 3.2, 1.49171),  # 1
    (29.808, 19.26, None),
    (35.284, 2.0, 1.51633),
    (20.805, 13.31, None),
    (-78.541, 2.0, 1.60311),  # 5
    (311.087, 7.1, None),
    (47.391, 5.65, 1.84666),
    (-629.939, 11.95, None),
    (-163.558, 4.52, 1.834),
    (-44.398, 8.55, None),  # 10
    (-26.656, 2.5, 1.84666),
    (41.606, 14.83, 1.6968),
    (-39.384, 10.0, None),
    (51.558, 16.78, 1.60311),
    (-163.385, 15.4, None),  # 15
    (64.745, 11.62, 1.49171),
    (-58.805, 2.85, None),
    (-41.53, 2.5, 1.51633),
    (-101.21, 20.07438, None),  # 19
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
