"""Projection lens for a television tube, 85.69 mm, F/0.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.326, -7.347e-07, -2.408e-11, -4.894e-14, -1.35e-18),
    4: (-5.183, -1.49e-07, -1.751e-11, 1.181e-14, 2.882e-18),
    6: (0.01, -6.043e-07, -1.634e-10, -8.278e-15, 1.713e-17),
    7: (-5.599, -1.266e-05, 1.026e-08, -6.781e-12, 2.26e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (93.53, 13.13, 1.492),  # 1
    (0.0, 41.46, None),
    (125.97, 26.84, 1.492),
    (-100.19, 0.1, None),
    (202.04, 11.21, 1.492),  # 5
    (4197.97, 35.41, None),
    (-34.63, 2.0, 1.492),
    (0.0, 0.07, None),
    (0.0, 9.0, 1.501),
    (0.0, 0.0, None),  # 10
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
