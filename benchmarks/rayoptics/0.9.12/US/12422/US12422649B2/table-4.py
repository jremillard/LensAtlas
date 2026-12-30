"""Camera lens, 5 elements, 16.4703 mm, f/1.9952. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.81  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.7753, -0.00026377, -5.0004e-06, 5.1806e-08, -2.3218e-09, 3.2511e-11),
    2: (-0.5435, -0.0004958, -1.1727e-05, 1.2197e-07, -5.6165e-09, 1.2706e-10),
    4: (0.0, -0.00020567, -5.1327e-06, -1.3783e-07, 1.3012e-09, -1.6459e-10),
    5: (0.0, -9.7421e-05, -2.6929e-06, -1.187e-07, 2.019e-09, -5.9585e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (10.4956, 3.4377, 1.59),  # 1
    (7.1244, 6.8007, None),
    (0.0, 0.1, None),
    (22.1347, 5.0, 1.59),
    (-12.5192, 0.1, None),  # 5
    (11.8833, 2.8782, 1.5),
    (-21.4162, 4.8, 1.67),
    (7.057, 0.7613, None),
    (10.438, 5.29, 1.75),
    (14.3501, 0.5, None),  # 10
    (0.0, 0.55, 1.52),
    (0.0, 2.0, None),
    (0.0, 0.5, 1.52),
    (0.0, 1.1323, None),  # 14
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
