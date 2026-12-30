"""Reproduction lens, 3 elements, 100 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.7216907, -1.283505e-06, 1.15519e-09, -1.509582e-11),
    2: (-13.9218207, 1.537746e-05, 4.118181e-09, 3.143229e-13),
    3: (0.0272158, -1.815969e-05, 8.323786e-10, 4.492697e-13),
    4: (-0.1434858, 1.098808e-06, 1.456882e-09, 9.761226e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (24.1, 19.47, 1.4923),  # 1
    (57.6, 2.81, None),
    (-27.79, 3.62, 1.5883),
    (100.23, 0.36, None),
    (0.0, 7.61, None),  # 5
    (210.4, 8.97, 1.7162),
    (-43.9, 83.7081, None),  # 7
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
