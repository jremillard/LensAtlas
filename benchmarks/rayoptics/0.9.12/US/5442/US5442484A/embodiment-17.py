"""Projection television lens with gap for a mirror, 41 mm F/4.5, embodiment 17. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (200.952916, -1.06096e-07, 5.89142e-11, 7.36031e-15, 7.01461e-18),
    16: (404.800069, 3.74221e-07, 1.90386e-11, 3.10185e-14, 6.70009e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (241.86167, 17.0, 1.6968),  # 1
    (1042.70429, 0.2, None),
    (197.11785, 5.0, 1.61293),
    (60.44744, 21.03, None),
    (352.58126, 4.0, 1.63854),  # 5
    (69.85648, 93.0, None),
    (637.3551, 14.0, 1.80518),
    (-125.28619, 11.45, None),
    (0.0, 59.18, None),
    (-60.25897, 3.0, 1.80518),  # 10
    (132.82538, 25.5, 1.713),
    (-58.94358, 0.2, None),
    (120.98851, 22.0, 1.6502),
    (-145.87655, 0.2, None),
    (-713.93564, 3.0, 1.5254),  # 15
    (1131.46191, 20.0, None),
    (0.0, 71.0, 1.5168),
    (0.0, 16.49533, None),  # 18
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
