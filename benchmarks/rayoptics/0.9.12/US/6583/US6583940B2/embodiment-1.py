"""Projection lens, 9 elements, 10.604 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.53  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-0.8, -1.6282e-05, -2.8393e-08, -8.6959e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (102.093, 2.5, 1.497),  # 1
    (18.897, 5.2, None),
    (24.049, 3.5, 1.493),
    (14.977, 35.0, None),
    (0.0, 0.0, None),  # 5
    (22.125, 1.7, 1.618),
    (10.676, 1.6, None),
    (13.113, 3.0, 1.7552),
    (313.074, 2.2, None),
    (0.0, 3.0, None),  # 10
    (0.0, 1.3, None),
    (-26.785, 1.3, 1.7552),
    (15.268, 5.2, 1.618),
    (-21.152, 0.5, None),
    (-402.914, 1.0, 1.6815),  # 15
    (21.671, 3.0, None),
    (663.887, 4.0, 1.4931),
    (-20.309, 0.3, None),
    (29.119, 6.9, 1.4931),
    (-29.298, 3.0, None),  # 20
    (0.0, 24.0, 1.5168),
    (0.0, 3.2, None),
    (0.0, 2.75, 1.47069),
    (0.0, 1.41421, None),  # 24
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
