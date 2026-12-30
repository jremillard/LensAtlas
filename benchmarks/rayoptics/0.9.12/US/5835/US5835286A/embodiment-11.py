"""Camera lens, 10 elements, 55 mm, f/1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -9.0893e-07, -7.2352e-10, 1.5898e-13, -2.264e-16),
    15: (0.0, -1.7092e-06, -2.6621e-10, 2.4384e-12, 2.3184e-16),
    17: (0.0, 7.8445e-06, -1.8394e-09, 1.694e-11, 9.7284e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (57.3044, 7.6187, 1.6968),  # 1
    (167.343, 0.1, None),
    (54.768, 7.4012, 1.80518),
    (282.173, 0.3, None),
    (177.7464, 2.6, 1.6668),  # 5
    (29.5115, 3.79, None),
    (43.5557, 8.5932, 1.7725),
    (-680.9226, 2.6, 1.71736),
    (31.4802, 7.5627, None),
    (0.0, 4.9384, None),  # 10
    (-55.2618, 2.2028, 1.6668),
    (37.2189, 12.1948, 1.7725),
    (-58.266, 0.1, None),
    (50.1138, 15.9262, 1.7725),
    (-100.1202, 2.3273, None),  # 15
    (-430.8372, 20.5787, 1.7725),
    (-120.5135, 4.0206, None),
    (-40.5468, 2.6, 1.6668),
    (383.8452, 7.006684, None),  # 19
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
