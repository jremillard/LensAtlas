"""Camera lens, 7 elements, 146.522 mm, f/4.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    13: (0.0, -1.8634e-05, 3.0483e-06, 3.9056e-07, -3.2473e-08, -1.0389e-09, 2.0886e-10, -7.6774e-12, 3.9298e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (30.98, 9.79, 1.7725),  # 1
    (90.1, 4.12, None),
    (-148.21, 2.54, 1.80518),
    (48.14, 8.16, None),
    (87.26, 7.69, 1.70154),  # 5
    (-66.72, 7.65, None),
    (131.0, 7.47, 1.5927),
    (-21.41, 2.54, 1.804),
    (51.83, 0.25, None),
    (35.62, 3.22, 1.49831),  # 10
    (220.05, 0.89, None),
    (0.0, 14.23, None),
    (-21.66, 2.54, 1.49171),
    (-33.536, 52.392, None),  # 14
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
