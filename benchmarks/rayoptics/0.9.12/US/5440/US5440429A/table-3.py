"""Projection lens for a television tube, 80.6098 mm, F/0.9919. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-14.41038, 2.11304e-06, -3.18374e-09, 1.35516e-12, -1.86997e-16),
    2: (-3.581048, 1.00733e-07, -1.34217e-09, 6.90624e-13, -4.21295e-17),
    5: (-0.472904, -4.69588e-07, -1.04153e-09, -8.98128e-13, 4.31881e-16),
    6: (-0.354117, 5.07524e-08, -1.07603e-09, -1.09049e-12, 5.708e-16),
    9: (1.161942, -6.1454e-06, 8.77725e-09, -5.6343e-12, 1.47918e-15),
    10: (-0.3, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (77.9439, 6.17, 1.492),  # 1
    (85.9769, 28.6057, None),
    (91.9486, 20.04, 1.517),
    (-157.2398, 2.4196, None),
    (59.9102, 5.4, 1.492),  # 5
    (57.4164, 8.7941, None),
    (-6284.4831, 12.22, 1.517),
    (-80.2058, 40.9399, None),
    (-62.8213, 4.1, 1.492),
    (-50.0, 10.0, 1.487),  # 10
    (0.0, 13.1, 1.551),
    (-350.0, 0.0, None),  # 12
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
