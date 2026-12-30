"""Telephoto lens, 3 elements, 27.84 mm, f/3.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (68.9592, -0.0023836, 0.00016159, -0.00013303, 4.0147e-05, -5.9403e-06, 4.8913e-07, -2.287e-08, 5.6775e-10, -5.8175e-12),
    2: (93.2008, -0.0018978, 0.00018589, -0.00013559, 4.0602e-05, -5.9627e-06, 4.8721e-07, -2.2584e-08, 5.5524e-10, -5.6237e-12),
    6: (-1.1642, 0.0039244, 0.0003087, -0.00018973, 3.9973e-05, -4.8594e-06, 3.5312e-07, -1.4949e-08, 3.373e-10, -3.1038e-12),
    7: (-4.3958, -0.0033631, 0.001109, -0.00026122, 4.2868e-05, -4.6287e-06, 3.1388e-07, -1.2719e-08, 2.7956e-10, -2.5478e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (37.3645, 0.3, 1.546),  # 1
    (44.5756, 1.6242, None),
    (0.0, 0.7592, None),
    (-13.8106, 1.2867, 1.642),
    (-6.5701, 1.0299, None),  # 5
    (-3.3423, 0.3, 1.666),
    (-3.8367, 6.5948, None),
    (0.0, 0.21, 1.517),
    (0.0, 20.962918, None),  # 9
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
