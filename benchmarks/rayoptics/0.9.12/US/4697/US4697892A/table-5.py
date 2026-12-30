"""Projection lens for a television tube, 102.6 mm, F/1.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (1.326, 1.31e-07, -1.47e-11, 3.6e-15, -1.49e-19),
    3: (0.01, -8.61e-08, -3.41e-11, 6.93e-15, -4.18e-18),
    6: (0.01, 4.01e-07, 9.31e-11, -5.68e-14, 1.2e-17),
    7: (0.01, -3.62e-06, 3.01e-09, -1.23e-12, 1.02e-16),
    8: (0.01, -5.35e-07, 6.69e-10, -2.22e-13, 3.59e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (387.282, 9.105, 1.491),  # 1
    (3076.051, 122.0, None),
    (63.686, 22.346, 1.491),
    (308.432, 3.702, None),
    (117.49, 13.067, 1.491),  # 5
    (-421.744, 56.049, None),
    (-45.332, 2.0, 1.491),
    (-725.992, 4.647977, None),  # 8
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
