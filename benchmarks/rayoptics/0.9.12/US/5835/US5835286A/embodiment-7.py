"""Camera lens, 8 elements, 50.5 mm, f/1.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -3.279e-06, -5.2925e-09, 3.1167e-12, -9.5978e-15),
    13: (0.0, 1.4228e-07, 1.9143e-09, -1.3915e-11, 2.6949e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (44.3183, 1.9, 1.53113),  # 1
    (34.6036, 0.1, None),
    (27.8357, 11.3587, 1.80518),
    (24.3295, 2.2463, None),
    (39.4816, 1.9, 1.80518),  # 5
    (19.4051, 7.3596, 1.618),
    (159.7589, 2.5666, None),
    (0.0, 3.3943, None),
    (-70.1636, 1.9, 1.59551),
    (32.3298, 5.9685, 1.7725),  # 10
    (-231.1346, 0.1, None),
    (78.2979, 9.0156, 1.7725),
    (-47.7298, 23.0405, None),
    (-22.3576, 1.9, 1.51728),
    (-125.0438, 7.056166, None),  # 15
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
