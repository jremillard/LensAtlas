"""Camera lens, 8 elements, 3.851 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-15.598, 0.000215384, -1.97135e-06, -9.09837e-09, 1.64347e-10),
    2: (-0.238, 0.000246494, 1.15045e-05, 8.6943e-07, 4.48159e-09),
    14: (-1.706, -0.000892675, 7.3067e-06, -1.24302e-06, 2.55988e-08),
    15: (0.0, 0.000231995, -2.39824e-05, 9.65739e-07, -1.85082e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (20.219, 1.474, 1.806),  # 1
    (4.083, 5.115, None),
    (-7.974, 3.347, 1.569),
    (-13.952, 0.12, None),
    (14.682, 1.519, 1.871),  # 5
    (-52.714, 0.488, None),
    (0.0, 2.791, None),
    (14.904, 1.728, 1.773),
    (-84.411, 0.12, None),
    (9.021, 3.601, 1.593),  # 10
    (-9.172, 0.005, 1.517),
    (-9.172, 0.55, 1.87),
    (13.245, 0.873, None),
    (8.421, 1.901, 1.619),
    (-49.122, 0.3, None),  # 15
    (0.0, 0.3, 1.517),
    (0.0, 3.778, None),  # 17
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
