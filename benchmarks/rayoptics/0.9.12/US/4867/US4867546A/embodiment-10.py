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
    1: (0.0, 0.0096277),
    13: (0.0, -0.032235),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (5.8227, 0.6155, 1.883),  # 1
    (1.7026, 1.0434, None),
    (2.3876, 0.4505, 1.788),
    (0.9653, 0.8366, None),
    (0.0, 0.1222, None),  # 5
    (-7.1626, 1.166, 1.58913),
    (-1.5456, 0.6796, None),
    (-5.629, 1.1942, 1.58913),
    (-2.7189, 0.1287, None),
    (3.5875, 2.0335, 1.618),  # 10
    (-2.1429, 0.352, 1.84666),
    (20.9041, 0.5519, None),
    (2.1991, 2.2863, 1.49109),
    (0.0, -0.050803, None),  # 14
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
