"""Telecentric projector lens with prism, 13.6 mm F/2.7, example 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.68  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-1.0, 4.7499e-06, -6.6618e-09, -1.767e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (60.143, 4.0, 1.48749),  # 1
    (26.338, 13.2, None),
    (71.695, 5.0, 1.4927),
    (14.814, 45.0, None),
    (36.83, 3.0, 1.85),  # 5
    (22.912, 1.5, None),
    (0.0, 0.7, None),
    (30.072, 3.5, 1.7552),
    (-112.407, 10.0, None),
    (51.037, 1.9, 1.74),  # 10
    (31.558, 2.0, None),
    (34.655, 6.5, 1.4931),
    (-33.461, 1.3, None),
    (-32.595, 2.0, 1.74),
    (36.697, 2.1, None),  # 15
    (40.227, 7.5, 1.4931),
    (-30.745, 0.3, None),
    (102.973, 2.4, 1.6815),
    (30.277, 4.1, None),
    (155.89, 5.5, 1.4931),  # 20
    (-45.887, 0.3, None),
    (38.02, 6.5, 1.4931),
    (-147.657, 8.0, None),
    (0.0, 33.0, 1.5168),
    (0.0, 0.7316591, None),  # 25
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
