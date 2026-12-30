"""Telecentric projector lens with prism, 13.6 mm F/3, example 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.68  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-1.0, -4.2119e-06, -9.3369e-09, 5.6418e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (59.162, 4.0, 1.48749),  # 1
    (26.134, 13.2, None),
    (153.479, 5.0, 1.4927),
    (18.419, 45.0, None),
    (35.872, 3.0, 1.85),  # 5
    (21.19, 1.5, None),
    (0.0, 0.7, None),
    (29.378, 3.5, 1.7552),
    (-178.054, 16.5, None),
    (90.864, 1.9, 1.7552),  # 10
    (31.425, 6.0, 1.618),
    (-43.387, 0.3, None),
    (-90.1, 2.0, 1.6815),
    (29.709, 2.1, None),
    (33.056, 7.0, 1.4931),  # 15
    (-40.667, 0.3, None),
    (169.674, 2.4, 1.6815),
    (30.391, 4.1, None),
    (111.899, 5.0, 1.4931),
    (-49.645, 0.3, None),  # 20
    (40.01, 5.0, 1.4931),
    (-189.313, 10.0, None),
    (0.0, 30.0, 1.5168),
    (0.0, 0.7871721, None),  # 24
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
