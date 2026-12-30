"""Miniature camera lens, 4 elements, 4.078 mm, f/4.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-12.3624, 0.0, -0.130462, 0.11607, -0.261064),
    3: (-0.366568, -0.121079, -0.0280057, 0.0928937, -0.0880623),
    4: (-2.20647, -0.314623, 0.469745, -0.0955122, -0.0782209),
    5: (1.68609, -0.0342262, 0.10881, -0.0105214, 0.00172397),
    6: (-10.6364, -0.0261412, 0.00433284, -0.0113261, 0.00412931),
    7: (0.541556, 0.052564, -0.0204724, 0.00240962, -0.000246846),
    8: (-0.703483, 0.0352387, 0.0208498, -0.00608099, 0.000340941),
    9: (-0.868417, 0.00587767, 0.00483556, -0.0010473, 5.4789e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.05, None),  # 1
    (2.996, 1.0, 1.5247),
    (-1.641, 0.44, None),
    (-0.677, 0.7, 1.58306),
    (-2.506, 0.1, None),  # 5
    (1.882, 1.26, 1.5247),
    (-3.332, 0.48, None),
    (-1.354, 0.72, 1.58306),
    (-2.31, 1.22, None),  # 9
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
