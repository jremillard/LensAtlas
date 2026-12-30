"""Projection lens for a television tube, 67.91 mm, F/1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (1.326, -1.306e-06, -1.032e-09, 4.428e-13, -5.432e-16, 4.663e-19, -1.984e-22),
    3: (0.01, 2.57e-08, -1.528e-10, 1.22e-14, -3.139e-16, -4.321e-20, 2.879e-22),
    4: (0.01, 5.337e-07, -2.943e-10, 5.879e-13, -5.148e-16, 7.578e-20, 2.282e-22),
    7: (0.01, -8.391e-06, 2.263e-08, -2.779e-11, 1.374e-14, 2.312e-18, -1.497e-21),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (83.645, 6.2, 1.492),  # 1
    (313.189, 21.698, None),
    (-95.418, 6.0, 1.492),
    (-85.851, 0.5, None),
    (94.246, 22.5, 1.517),  # 5
    (-66.661, 44.437, None),
    (-34.347, 2.0, 1.492),
    (0.0, 2.202127, None),  # 8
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
