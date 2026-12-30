"""Projection lens for a television tube, 102.628 mm, F/1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10
    1: (0.0, 0.0002777, 0.0, -2.211e-07, 0.0, -4.175e-11, 0.0, 2.75e-15, 0.0, -2.111e-18),
    4: (0.0, 0.0, 0.0, 4.302e-10, 0.0, 1.452e-13, 0.0, 2.258e-17, 0.0, 9.156e-21),
    6: (0.0, 0.0, -1.4e-06, 6.216e-07, 2.759e-10, -4.016e-10, -8.725e-13, 2.401e-13, -6.806e-17, -5.141e-17),
    7: (0.0, 0.0, 0.0, -4.078e-09, 0.0, 6.048e-12, 0.0, 2.721e-15, 0.0, 1.242e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (120.647, 11.99, 1.49375),  # 1
    (1098.831, 61.56, None),
    (816.601, 19.43, 1.60548),
    (-111.921, 0.12, None),
    (71.218, 19.82, 1.49375),  # 5
    (85.199, 49.68, None),
    (-59.534, 5.0, 1.51825),
    (0.0, 0.17, None),
    (0.0, 6.1, 1.442),
    (0.0, 10.9, 1.54212),  # 10
    (5000.0, 0.0, None),  # 11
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
                coefs=[0.0, *terms],  # starts with r^1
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
