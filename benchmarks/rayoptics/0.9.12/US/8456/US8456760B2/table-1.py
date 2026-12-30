"""Miniature camera lens, 3 elements, 2.38 mm, f/2.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (4.348, -0.1404, -0.3103, 0.7103, -2.1641),
    2: (0.0, 0.0259, -0.2896, 1.8355, -1.6354),
    3: (-0.515, 0.0528, -1.4223, 3.9463, -2.405),
    4: (-2.6641, -0.4343, 0.1695, -0.0071, 0.1008),
    5: (0.0, -0.3171, 0.1164, 0.1188, -0.1543),
    6: (-6.7585, -0.2152, 0.1657, -0.085, 0.0146),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.59, 0.44, 1.53),  # 1
    (59.65, 0.47, None),
    (-1.13, 0.72, 1.53),
    (-0.62, 0.06, None),
    (3.25, 0.52, 1.63),  # 5
    (0.86, 0.85, None),
    (0.0, 0.3, 1.52),
    (0.0, 0.08, None),  # 8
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
