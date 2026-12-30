"""Scanner reading lens, 6 elements, 43 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (18.302181, -2.64416e-06, 5.47168e-09, 1.23761e-11, 5.67434e-13),
    10: (-0.023854, 1.74573e-06, -1.37818e-08, 1.01485e-11, 4.24066e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.108, 5.946, 1.72916),  # 1
    (122.696, 2.043, 1.78472),
    (42.758, 0.1, None),
    (13.441, 3.115, 1.84666),
    (9.744, 10.408, None),  # 5
    (-9.642, 2.858, 1.74077),
    (-13.545, 0.1, None),
    (-115.595, 1.0, 1.68893),
    (82.515, 5.692, 1.72916),
    (-19.815, 27.971, None),  # 10
    (0.0, 0.7, 1.51633),
    (0.0, 1.133843, None),  # 12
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
