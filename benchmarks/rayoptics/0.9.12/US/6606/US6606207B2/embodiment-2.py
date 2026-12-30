"""Reproduction lens, 6 elements, 39.62 mm, f/5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0139997, -8.93844e-06, 9.02373e-08, -3.17409e-09, 2.2644e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (16.424, 5.07, 1.6968),  # 1
    (27.592, 0.57, None),
    (-31.72, 1.79, 1.76182),
    (158.255, 0.64, None),
    (0.0, 1.2, None),  # 5
    (26.171, 6.03, 1.7725),
    (-20.554, 0.54, None),
    (-11.801, 3.47, 1.74077),
    (-12.93, 5.58, None),
    (-11.355, 2.39, 1.62588),  # 10
    (-18.7, 1.17, None),
    (-11.86, 1.82, 1.62588),
    (-19.709, 2.3, None),
    (0.0, 0.7, 1.51633),
    (0.0, 1.3, None),  # 15
    (0.0, 0.7, 1.51633),
    (0.0, 19.714557, None),  # 17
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
