"""Projection television lens, 134.08 mm F/1.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 531.0  # nm
STOP = 3  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -8.255398e-08, -6.631743e-12, 2.421203e-15, -4.982642e-19),
    3: (0.0, -9.678115e-08, 7.935195e-12, -9.401774e-15, 7.31513e-19),
    6: (-3.5, -4.548829e-08, -1.385337e-11, 2.155369e-15, -3.659516e-19),
    7: (-1.0, -2.067195e-07, -1.038184e-10, 1.031064e-14, -7.903129e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (205.836, 10.0, 1.49397),  # 1
    (830.02, 60.0, None),
    (119.15, 10.0, 1.49397),
    (166.558, 32.0, None),
    (152.31, 22.0, 1.49397),  # 5
    (-150.573, 87.0, None),
    (-50.148, 6.0, 1.49397),
    (-1000.0, 5.0, None),
    (0.0, 10.0, 1.51953),  # 9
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
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
