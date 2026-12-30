"""Camera lens, 8 elements, 28.25 mm, f/2.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 7.8002e-07, -1.7613e-08, 1.7098e-10, -1.4588e-12),
    14: (0.0561, -5.0025e-05, 8.0207e-07, -7.1319e-09, 2.4072e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (82.6312, 2.33, 1.48749),  # 1
    (16.2594, 3.431, None),
    (22.6416, 4.835, 1.84666),
    (22.0253, 5.079, None),
    (17.8591, 6.032, 1.80518),  # 5
    (8.998, 3.916, 1.56965),
    (-48.7978, 0.834, None),
    (0.0, 1.735, None),
    (-18.0589, 2.655, 1.58215),
    (18.7548, 4.472, 1.7725),  # 10
    (-22.6718, 5.483, None),
    (585.5052, 2.502, 1.741),
    (-42.041, 11.595, None),
    (-13.3155, 0.95, 1.48749),
    (-37.0931, 9.796947, None),  # 15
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
