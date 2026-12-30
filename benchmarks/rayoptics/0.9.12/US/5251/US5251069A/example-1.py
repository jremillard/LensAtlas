"""Small lens for an image sensor, 2 elements, 6.01 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.3  # no value depends on it
DISTANCE = 308.386  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.94624, 0.00713727, 7.7811e-06, 0.0, 0.0),
    2: (-1.3005, -0.0135549, 0.00297119, 0.0, 0.0),
    3: (-0.978653, -0.0428196, 0.00759195, -0.000637356, -3.19293e-06),
    4: (-7.89604, 0.00227504, -0.00438489, 0.00102247, -7.49587e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.042, 5.74, 1.49399),  # 1
    (12.99, 0.5, None),
    (3.0, 1.0, 1.49399),
    (2.66, 0.5, None),
    (0.0, 0.7, 1.51825),  # 5
    (0.0, 0.1791, None),  # 6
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
