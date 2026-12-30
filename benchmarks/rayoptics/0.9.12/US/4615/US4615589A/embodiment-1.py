"""Projection lens for a television tube, F/0.91, 42 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.56356e-07, 3.2371e-12, -1.40243e-14, -1.90278e-19),
    2: (0.0, 5.60182e-08, 5.47599e-12, -1.03727e-14, 1.66821e-18),
    5: (0.0, -2.31446e-06, 2.62445e-09, -8.12212e-13, 2.75048e-16),
    6: (0.0, -1.27916e-06, 6.26591e-10, -2.09727e-13, 4.68662e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (81.31, 26.32, 1.493),  # 1
    (-11224.0, 68.67, None),
    (93.71, 21.05, 1.591),
    (-177.51, 31.51, None),
    (-47.6, 5.26, 1.493),  # 5
    (285.62, 13.13, None),
    (0.0, 8.26, 1.507),  # 7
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
