"""Endoscope objective, 7 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4
    1: (0.0, 0.0079514),
    13: (0.0, -0.026623),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (16.1623, 0.7273, 1.49109),  # 1
    (1.6598, 1.251, None),
    (19.6061, 1.1736, 1.788),
    (1.9317, 1.0628, None),
    (0.0, 0.1119, None),  # 5
    (14.1042, 1.2096, 1.58913),
    (-2.9033, 0.6212, None),
    (-17.7424, 1.1115, 1.58913),
    (-3.1102, 0.1372, None),
    (6.4185, 2.1674, 1.618),  # 10
    (-2.284, 0.2467, 1.84666),
    (-8.1806, 0.6832, None),
    (2.5389, 2.505, 1.49109),
    (0.0, -0.04680429, None),  # 14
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
