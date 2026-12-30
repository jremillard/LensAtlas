"""Endoscope objective, 11 elements, 1 mm, f/5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6, A8
    1: (0.0, 0.094982, 0.0029303, 9.4836e-05, 0.0),
    14: (0.0, 0.0, -0.015782, 0.0005701, -0.00062758),
    22: (0.0, 0.0, 0.0041262, -3.2732e-06, -9.4554e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.202, 1.8061),  # 1
    (1.4616, 1.2615, None),
    (-13.4981, 0.3505, 1.883),
    (2.9393, 1.3078, None),
    (-40.1282, 1.2811, 1.60717),  # 5
    (-3.0037, 1.3906, None),
    (-34.4369, 1.2036, 1.497),
    (-2.0586, 0.2105, None),
    (0.0, 0.3601, None),
    (-1.6992, 0.2223, 1.7725),  # 10
    (1.2067, 1.0362, 1.6727),
    (-6.2799, 0.6948, None),
    (-9.3087, 0.9763, 1.56384),
    (-3.4161, 0.1347, None),
    (0.0, 0.3367, 1.51633),  # 15
    (0.0, 0.8081, None),
    (-17.4362, 0.9428, 1.53256),
    (-2.4312, 0.3367, 1.84666),
    (-5.0008, 0.0673, None),
    (6.5728, 1.064, 1.72916),  # 20
    (-4.3771, 0.3367, 1.72825),
    (-15.403, 0.9966, None),
    (0.0, 1.7306, 1.54869),
    (0.0, 1.0101, 1.51633),
    (0.0, 5.1973, 1.695),  # 25
    (0.0, 0.0013, None),
    (0.0, 0.7286, 1.695),
    (0.0, 0.0011, None),
    (0.0, 0.3367, 1.51633),
    (0.0, -0.1815504, None),  # 30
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
                coefs=[*terms],  # starts with r^2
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
