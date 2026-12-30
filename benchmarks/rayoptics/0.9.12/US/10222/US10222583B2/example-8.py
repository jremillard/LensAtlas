"""Wide-angle lens, 3 elements, 0.64 mm, f/2.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.032  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-8.9858, 0.063348, -0.018573, 0.0028706, -0.00022077, 6.9965e-06),
    2: (-23.224, 0.24219, -0.093895, 0.038686, -0.18527, 0.18539),
    4: (-6.0319, -1.7447, 11.304, -233.56, -3917.8, 37261.0),
    5: (-0.74618, 17.655, -192.45, 1262.0, -3912.3, 2627.9),
    6: (-1.4085, 20.282, -328.4, 1899.6, -4684.3, 4900.5),
    7: (7.7767, 5.8881, -60.67, 278.81, -667.9, 726.39),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-1.26, 1.645, 1.534),  # 1
    (-1.506, 0.686, None),
    (0.0, 0.02, None),
    (1.09, 0.511, 1.544),
    (-0.228, 0.071, None),  # 5
    (-0.257, 0.2, 1.639),
    (-1.711, 0.2, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.117, None),  # 9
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
