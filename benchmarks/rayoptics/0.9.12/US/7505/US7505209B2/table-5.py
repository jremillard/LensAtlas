"""Projection lens, 9 elements, 4.78 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-4.3432, -3.6052e-06, 1.27354e-08, -9.46646e-12, 3.30199e-15),
    2: (-1.43872, -1.33545e-05, 2.88678e-08, -2.30015e-11, 5.53763e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (30.7719, 4.0, 1.52),  # 1
    (18.5371, 19.1527, None),
    (134.1675, 3.5, 1.59),
    (18.6371, 11.0436, None),
    (920.8331, 2.4, 1.49),  # 5
    (21.1916, 54.4844, None),
    (60.8982, 5.1, 1.81),
    (-150.7991, 39.739, None),
    (24.2223, 6.5, 1.5),
    (-15.0487, 2.0, 1.81),  # 10
    (26.8, 0.8112, None),
    (37.5919, 4.0, 1.49),
    (-23.3023, 2.2391, None),
    (29.9807, 4.0, 1.49),
    (-46.0619, 0.1625, None),  # 15
    (-140.5719, 3.0, 1.85),
    (-47.5584, 3.0465, None),
    (0.0, 10.0, 1.52),
    (0.0, 4.5, None),
    (0.0, 3.0, 1.49),  # 20
    (0.0, 0.48, None),  # 21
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
