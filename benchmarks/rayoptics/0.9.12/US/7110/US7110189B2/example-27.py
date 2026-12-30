"""Camera lens, 3 elements, 26 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.939621, 8.25796e-05, 2.72063e-06, -2.2629e-07, 1.14055e-10),
    5: (0.249646, 7.78997e-05, 1.18821e-05, -5.98474e-07, 1.09171e-08),
    6: (0.0, -6.09265e-05, -4.81542e-06, 8.15443e-08, -3.6179e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.14, 2.28, 1.492),  # 1
    (5.824, 5.0, None),
    (0.0, 0.64, None),
    (19.399, 3.17, 1.492),
    (-8.165, 3.74, None),  # 5
    (-12.023, 1.1, 1.492),
    (43.786, 15.54005, None),  # 7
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
