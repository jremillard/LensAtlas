"""Camera lens, 7 elements, 9.938 mm, f/1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.48  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    11: (-96.464, 6.2496e-05, -3.6998e-06, 2.2072e-08, -8.2547e-10, 8.8536e-12, -2.1121e-13, -5.5385e-16, 3.0697e-17, -5.7859e-19),
    12: (-153.51, -9.1973e-05, 2.7279e-06, -2.379e-08, -2.1343e-11, -1.7875e-11, -4.3287e-14, -1.1874e-15, 8.3538e-18, 2.3131e-19),
    13: (-12.084, -0.00073405, -9.9341e-06, 1.68e-07, -1.7911e-09, 3.0219e-11, -1.6264e-13, -3.6488e-15, -1.2038e-16, -4.8431e-18),
    14: (-6.8598, -0.00069922, -7.0965e-07, 1.0421e-07, -1.0453e-09, 1.6217e-11, -2.5703e-13, 8.8356e-16, -3.3521e-18, 1.1351e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (17.252, 8.532, 2.1042),  # 1
    (7.587, 10.273, None),
    (-86.459, 5.189, 1.74),
    (-1296.88, 0.19, None),
    (14.129, 3.533, 1.9037),  # 5
    (-26.542, 2.883, None),
    (-10.96, 1.834, 1.8467),
    (-24.292, 0.196, None),
    (25.621, 2.5, 1.9108),
    (-52.286, 1.199, None),  # 10
    (27.734, 2.866, 1.8061),
    (28.539, 2.402, None),
    (11.226, 2.295, 1.8061),
    (10.622, 1.715, None),
    (0.0, 0.5, 1.4585),  # 15
    (0.0, 1.194, None),  # 16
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
