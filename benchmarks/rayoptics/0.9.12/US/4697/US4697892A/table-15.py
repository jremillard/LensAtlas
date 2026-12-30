"""Projection lens for a television tube, 56.5 mm, F/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (1.326, 8.05e-07, -1.55e-10, 2.12e-13, -1.48e-17),
    4: (0.01, 2.02e-06, 1.52e-09, -9.2e-13, 1.04e-15),
    6: (-0.01, 5.58e-07, 2.03e-12, -2.37e-13, 1.67e-17),
    7: (0.01, -1.91e-05, 3.69e-08, -1.74e-11, -9.76e-15),
    8: (0.01, -1.17e-05, 1.76e-08, -1.18e-11, 2.82e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (108.183, 7.287, 1.491),  # 1
    (336.795, 62.0, None),
    (39.019, 9.631, 1.491),
    (87.6, 1.379, None),
    (82.01, 10.327, 1.491),  # 5
    (-89.817, 39.714, None),
    (-27.17, 2.0, 1.491),
    (410.441, 0.0, None),  # 8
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
