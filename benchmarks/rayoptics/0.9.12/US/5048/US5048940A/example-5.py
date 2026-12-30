"""Projection television lens with liquid cooling, 112.6 mm F/1.1, example 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 543.0  # nm
STOP = 10
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.3369e-06, 8.1842e-10, -4.5236e-13, 8.464e-17),
    4: (0.0, -1.295e-06, 1.1607e-09, -6.4488e-13, 1.3075e-16),
    11: (0.0, -1.9195e-06, 7.3737e-10, -1.4862e-12, 6.6802e-17),
    12: (0.0, -1.2723e-06, -6.5252e-11, -8.5673e-13, 3.4802e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (86.086, 25.0, 1.59162),  # 1
    (-987.32, 1.0, None),
    (116.06, 5.0, 1.49425),
    (102.47, 13.0, None),
    (-290.41, 5.0, 1.7049),  # 5
    (156.85, 21.782, None),
    (74.87, 26.0, 1.59162),
    (-101.94, 5.0, 1.62444),
    (-202.26, 1.0, None),
    (0.0, 13.013, None),  # 10
    (177.93, 8.8, 1.49425),
    (-487.45, 20.455, None),
    (-55.328, 5.5, 1.62444),
    (-334.62, 26.0, 1.41651),
    (0.0, 14.147, 1.5398),  # 15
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
