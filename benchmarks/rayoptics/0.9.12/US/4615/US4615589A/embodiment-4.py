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
    1: (0.0, -2.62514e-07, 1.65749e-11, -1.15022e-14, 2.08546e-19),
    2: (0.0, 6.31935e-08, 1.66052e-11, -8.53085e-15, 1.84499e-18),
    5: (0.0, -2.37721e-06, 2.71072e-09, -7.82137e-13, 2.23478e-16),
    6: (0.0, -1.24575e-06, 5.99609e-10, -1.7152e-13, 4.68038e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (81.65, 25.86, 1.493),  # 1
    (-1725.11, 71.74, None),
    (91.89, 20.74, 1.591),
    (-173.96, 28.79, None),
    (-48.98, 5.29, 1.493),  # 5
    (230.42, 12.84, None),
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
