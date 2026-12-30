"""Projection television lens of three plastic lenses, 100 mm F/1.1, example 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.0, -6.7867e-08, -1.5768e-11, 2.8799e-15, -1.4631e-19),
    3: (-1.0, 2.0467e-07, 3.2218e-11, -1.5464e-14, 5.8936e-18),
    4: (-1.0, 4.2749e-07, -5.0588e-11, 3.0445e-16, 3.0026e-18),
    5: (-1.0, -4.3988e-06, 7.6661e-10, 7.4497e-13, -7.861e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (961.556953, 2.7, 1.492),  # 1
    (0.0, 139.4, None),
    (62.177454, 31.0, 1.492),
    (-148.385565, 69.2, None),
    (-57.847606, 3.0, 1.492),  # 5
    (0.0, 2.564081, None),  # 6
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
