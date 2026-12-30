"""Illumination lens of a lithography machine with two aspheric plates, 191.791 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 2.14813e-07, -6.32785e-12, -8.10179e-15),
    13: (0.0, -7.90449e-08, -9.49817e-11, 5.85307e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 80.0, None),  # 1
    (104.153, 8.0, 1.508456),
    (78.09, 16.239, None),
    (117.76, 23.0, 1.508456),
    (549.967, 0.5, None),  # 5
    (110.038, 14.0, 1.508456),
    (162.457, 132.935, None),
    (318.463, 33.5, 1.508456),
    (-170.079, 29.2, None),
    (0.0, 8.0, 1.508456),  # 10
    (0.0, 5.6, None),
    (0.0, 8.5, 1.508456),
    (0.0, 22.8, None),  # 13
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
