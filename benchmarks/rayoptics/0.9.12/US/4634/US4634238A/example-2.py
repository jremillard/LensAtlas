"""Projection television lens of three plastic lenses, 100 mm F/1.1, example 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.0, -1.3608e-08, -2.5843e-11, 4.7488e-15, -4.1794e-19),
    3: (-1.0, 2.7053e-07, 1.781e-11, 3.6654e-14, -1.1041e-17),
    4: (-1.0, 4.7409e-07, -1.274e-11, -8.3934e-15, -1.444e-18),
    5: (-1.0, -5.9754e-06, 2.8544e-09, -3.8694e-13, -8.7292e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (155.293971, 4.4, 1.492),  # 1
    (220.44, 138.9, None),
    (58.548009, 30.9, 1.492),
    (-154.530844, 62.5, None),
    (-56.394582, 3.0, 1.492),  # 5
    (0.0, 2.119295, None),  # 6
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
