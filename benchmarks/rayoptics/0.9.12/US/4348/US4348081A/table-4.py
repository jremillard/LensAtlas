"""Projection lens for a television tube, 86.04 mm, F/0.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.326, -7.191e-07, -9.177e-12, -4.67e-14, -1.791e-18),
    3: (-1.0, -1.232e-08, -6.531e-12, -2.263e-15, -8.525e-19),
    5: (-1.0, 2.028e-07, 1.26e-10, 2.751e-14, 2.374e-18),
    7: (-5.599, -1.143e-05, 9.417e-09, -6.63e-12, 2.404e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (95.35, 11.52, 1.492),  # 1
    (1924.8, 42.33, None),
    (129.91, 27.8, 1.492),
    (-118.98, 0.0, None),
    (148.38, 10.97, 1.492),  # 5
    (13409.13, 37.84, None),
    (-38.03, 2.0, 1.492),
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
