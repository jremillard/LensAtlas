"""Projection lens, 6 elements, 1 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    1: (0.0, -0.2036285, 0.1460843, -0.9539754, 1.860924, -0.02886551, -3.32299, 3.534032, -1.237622, 0.02546227, 0.01445367, 0.007126354, 0.003228488),
    2: (-1.0, -0.2100422, 0.1316499, -0.1268034, -0.5027304, 1.89013, 1.625919, -7.546776, 5.304482, -0.2235082, -0.123416, -0.06223058, -0.02957825),
    12: (0.0, 0.0, -0.05625299, 0.03760522, -0.06833509, -0.007433341, -0.02175293, 0.00569356, -0.0418737, 0.0, 0.0, 0.0, 0.0),
    13: (0.0, 0.0, -0.02203896, 0.05812136, -0.07846308, -0.003719954, -0.04687628, -0.0002365584, 0.003730573, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.076, 0.15, 1.491),  # 1
    (0.596, 1.5, None),
    (0.0, 0.36, None),
    (1.971, 0.3, 1.7234),
    (-5.978, 1.23, None),  # 5
    (-1.057, 0.06, 1.8052),
    (2.995, 0.03, None),
    (4.023, 0.47, 1.5163),
    (-1.241, 0.01, None),
    (2.581, 0.53, 1.4875),  # 10
    (-1.874, 0.01, None),
    (2.027, 0.28, 1.491),
    (10.189, 0.54, None),
    (0.0, 1.54, 1.5163),
    (0.0, 0.005618386, None),  # 15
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
