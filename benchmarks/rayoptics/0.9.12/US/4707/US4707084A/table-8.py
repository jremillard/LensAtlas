"""Projection lens for a television tube, 77.905 mm, F/1.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.01, 3.61e-07, -9.96e-11, 6.12e-14, -5.98e-18),
    3: (-1.0, 2.6e-07, 4.62e-11, 1.28e-13, -6.85e-17),
    4: (0.01, 8.94e-07, 3.32e-10, 4.58e-14, -5.42e-17),
    7: (-1.0, -7.08e-06, 5.52e-09, -5.52e-12, 1.36e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-1125.147, 6.243, 1.491),  # 1
    (241.451, 28.374, None),
    (57.144, 22.655, 1.491),
    (-738.941, 14.932, None),
    (358.66, 18.726, 1.613),  # 5
    (-90.673, 46.54, None),
    (-42.831, 2.0, 1.491),
    (0.0, 7.030564, None),  # 8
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
