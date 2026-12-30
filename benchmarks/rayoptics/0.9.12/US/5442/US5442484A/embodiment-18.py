"""Projection television lens with gap for a mirror, 41 mm F/4.5, embodiment 18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (200.354009, -1.10832e-07, 5.36294e-11, 6.56798e-15, 6.77723e-18),
    16: (321.788587, 3.54296e-07, 2.12024e-11, 2.91269e-14, 5.6662e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (246.28621, 17.0, 1.6968),  # 1
    (1088.41351, 0.2, None),
    (206.70541, 5.0, 1.61293),
    (61.27672, 20.63, None),
    (324.37105, 4.0, 1.63854),  # 5
    (69.56946, 93.0, None),
    (718.53096, 14.0, 1.80518),
    (-124.22263, 12.71, None),
    (0.0, 58.98, None),
    (-60.81688, 3.0, 1.80518),  # 10
    (134.68545, 25.5, 1.713),
    (-58.81675, 0.2, None),
    (128.92691, 22.0, 1.6779),
    (-152.22962, 0.2, None),
    (-717.64984, 3.21, 1.5254),  # 15
    (1312.42964, 20.0, None),
    (0.0, 71.0, 1.5168),
    (0.0, 16.4962, None),  # 18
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
