"""Wide-angle lens, 3 elements, 1.5 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 830.0  # nm
STOP = 3
EPD = 0.075  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-19.02, 0.64127, -16.658, 149.91, -738.13, 1810.4, -1785.1, 0.0),
    2: (-28.978, -3.4861, 31.572, -298.02, 2004.4, -7562.4, 11759.0, 0.0),
    4: (-0.35042, -3.1525, 65.038, -568.87, 3047.5, -7990.4, 8425.0, 0.0),
    5: (-3.3265, -3.5717, 19.678, -66.722, 127.91, -111.59, 29.689, 0.0),
    6: (-64.241, 1.2312, -2.8828, 2.7424, -0.037008, -1.9881, 1.4226, -0.31501),
    7: (-23.035, -0.71902, 2.8905, -6.6114, 8.3281, -5.8095, 2.0974, -0.30514),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.467, 0.677, 1.569),  # 1
    (-1.006, -0.089, None),
    (0.0, 0.42, None),
    (-0.431, 0.607, 1.569),
    (-0.25, 0.026, None),  # 5
    (-0.969, 0.38, 1.569),
    (0.592, 0.32, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.2231, None),  # 9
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
