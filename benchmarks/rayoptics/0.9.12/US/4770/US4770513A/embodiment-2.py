"""Projection lens for a television tube, 149.4 mm, F/1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1802.3  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -5.915e-08, -9.904e-12, 1.74e-15, -2e-19),
    7: (0.0, 2.645e-07, -1.476e-10, 7.985e-14, -1.731e-17),
    8: (-1.0, 3.326e-07, -7.211e-10, 2.712e-13, -4.693e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (147.614, 17.5, 1.49311),  # 1
    (1238.391, 100.0, None),
    (139.32, 24.0, 1.62287),
    (-139.32, 6.0, 1.6241),
    (-331.819, 22.3, None),  # 5
    (116.134, 9.0, 1.49311),
    (102.423, 44.0, None),
    (-64.983, 7.0, 1.49311),
    (0.0, 0.0, None),
    (0.0, 15.0, 1.41),  # 10
    (0.0, 7.1, 1.51872),
    (0.0, 0.0, None),  # 12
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
