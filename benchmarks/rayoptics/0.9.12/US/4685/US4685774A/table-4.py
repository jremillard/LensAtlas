"""Projection lens for a television tube, 78.46 mm, F/1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -3.228e-07, -5.975e-10, 1.621e-13, -1.125e-17, -9.129e-20, -6.032e-23),
    2: (0.0, 7.572e-07, -7.962e-11, 1.91e-13, 1.329e-16, -1.08e-19, -2.983e-23),
    3: (-1.0, -4.326e-07, 6.723e-11, 4.057e-14, -1.047e-18, -3.139e-21, 4.742e-24),
    4: (-1.0, -3.014e-07, -5.533e-11, -7.621e-14, 7.864e-18, 1.77e-20, 7.948e-27),
    5: (0.01, -2.796e-06, 2.3e-09, -9.769e-13, 2.174e-15, -3.218e-18, 1.639e-21),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (58.718, 7.0, 1.491),  # 1
    (121.874, 22.889, None),
    (100.773, 27.0, 1.491),
    (-65.053, 42.766, None),
    (-38.67, 2.0, 1.491),  # 5
    (0.0, 6.869609, None),  # 6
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
