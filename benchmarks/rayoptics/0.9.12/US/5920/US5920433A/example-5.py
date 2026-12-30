"""Camera lens, 9 elements, 21.86 mm, f/1.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-1.0595, 2.73919e-06, -5.58766e-10, 4.81445e-13),
    14: (-0.410766, -3.88384e-06, 7.61938e-10, -4.40278e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (85.441, 3.2, 1.49171),  # 1
    (29.261, 21.27, None),
    (67.896, 2.0, 1.60311),
    (24.641, 21.56, None),
    (55.696, 4.67, 1.84666),  # 5
    (225.731, 15.35, None),
    (-270.587, 5.27, 1.834),
    (-45.202, 11.75, None),
    (-28.818, 2.5, 1.84666),
    (53.053, 15.62, 1.6968),  # 10
    (-40.035, 0.25, None),
    (47.476, 15.72, 1.60311),
    (-189.244, 17.93, None),
    (45.871, 9.0, 1.49171),
    (-81.095, 3.81, None),  # 15
    (-38.326, 2.5, 1.51633),
    (-250.55, 13.608595, None),  # 17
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
