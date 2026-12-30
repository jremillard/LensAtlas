"""Projection television lens, 85 mm, NA 0.385, three aspheric surfaces. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.0, -1.32602e-06, 8.93281e-10, -1.25369e-12, 5.75593e-16, -1.12343e-19),
    6: (-1.0, 7.53203e-08, -1.12248e-10, 4.40464e-14, -7.4077e-18, 1.40561e-21),
    7: (-1.0, -3.5874e-06, 6.1317e-10, 1.14572e-13, -3.26357e-16, 4.36284e-20),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (102.60578, 10.0, 1.49),  # 1
    (115.8749, 21.08, None),
    (98.09692, 3.0, 1.625),
    (52.63158, 33.4, 1.592),
    (-82.64463, 0.22, 1.57),  # 5
    (-76.827102, 60.93, None),
    (-43.047042, 3.0, 1.49),
    (0.0, 2.685584, None),  # 8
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
