"""Projection television lens, 134.115 mm F/1.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 531.0  # nm
STOP = 3  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -7.338372e-08, -4.898615e-12, 1.589234e-15, -3.713102e-19),
    3: (0.0, -9.699471e-08, 5.23779e-12, -7.595132e-15, 6.318694e-19),
    6: (-3.5, -3.986701e-08, -1.130604e-11, 2.190766e-15, -3.620652e-19),
    7: (-1.0, -1.974215e-07, -8.182484e-11, 9.704079e-16, 1.116255e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (205.166, 10.0, 1.49397),  # 1
    (782.238, 52.0, None),
    (118.384, 10.0, 1.49397),
    (165.936, 40.0, None),
    (148.675, 22.0, 1.49397),  # 5
    (-151.726, 86.0, None),
    (-49.814, 6.0, 1.49397),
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
