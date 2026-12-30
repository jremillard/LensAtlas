"""Telecentric projector lens with prism, 13.6 mm F/3, example 9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.68  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-1.0, -3.3182e-06, -6.8448e-09, -4.959e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (59.213, 4.0, 1.48749),  # 1
    (26.145, 13.2, None),
    (132.012, 5.0, 1.4927),
    (17.745, 45.0, None),
    (35.137, 3.0, 1.85),  # 5
    (21.523, 1.2, None),
    (0.0, 1.0, None),
    (28.429, 3.5, 1.7552),
    (-167.639, 14.5, None),
    (174.597, 1.9, 1.7552),  # 10
    (31.502, 6.0, 1.618),
    (-60.985, 2.3, None),
    (-104.5, 2.0, 1.74),
    (32.501, 2.1, None),
    (37.86, 7.0, 1.618),  # 15
    (-44.78, 0.3, None),
    (115.137, 2.4, 1.74),
    (31.889, 4.1, None),
    (143.235, 5.0, 1.48749),
    (-48.763, 0.3, None),  # 20
    (42.427, 5.0, 1.48749),
    (-97.679, 10.0, None),
    (0.0, 30.0, 1.5168),
    (0.0, 0.8632581, None),  # 24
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
