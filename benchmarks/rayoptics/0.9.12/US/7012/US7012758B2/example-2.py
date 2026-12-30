"""Wide-angle projection lens for a mirror chip, 10.27 mm, F/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.51  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-0.882, -5.95803e-06, -3.40314e-09, -3.55198e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (80.4266, 4.3, 1.6204),  # 1
    (38.3472, 14.6969, None),
    (79.3991, 3.3, 1.6584),
    (31.1625, 6.9024, None),
    (37.7721, 3.8, 1.5305),  # 5
    (17.9192, 92.0019, None),
    (196.242, 5.1208, 1.7433),
    (-141.204, 21.799, None),
    (39.2986, 4.9293, 1.5814),
    (247.087, 19.1733, None),  # 10
    (0.0, 1.7269, None),
    (-41.4259, 2.4999, 1.8061),
    (38.6209, 0.3322, None),
    (61.0028, 3.8431, 1.4875),
    (-27.194, 17.0348, None),  # 15
    (169.499, 3.2805, 1.8061),
    (28.2157, 8.8764, 1.4875),
    (-49.9146, 1.573, None),
    (37.9685, 8.9998, 1.497),
    (-49.6922, 4.8, None),  # 20
    (0.0, 24.0, 1.5168),
    (0.0, 3.5, None),
    (0.0, 3.0, 1.5085),
    (0.0, 0.5, None),  # 24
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
