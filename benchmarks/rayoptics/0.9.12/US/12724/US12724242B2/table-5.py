"""Camera lens, 8 elements, 7.681 mm, f/1.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.38  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    6: (8.1312, -0.00057574, -2.1811e-05, 6.0811e-07, -6.8337e-08, 1.9317e-09, -4.2359e-11, 2.4349e-13, 1.3872e-14, -1.9386e-15),
    7: (0.1829, 0.00010531, -1.1082e-05, 2.97e-07, -2.7739e-08, 8.6712e-10, -7.8225e-12, -3.3555e-13, -1.1628e-14, 3.3478e-16),
    12: (34.105, 0.0005629, -3.9872e-06, -2.4854e-07, 1.4357e-08, 1.8238e-10, -4.5014e-12, -3.8498e-13, -6.2337e-15, 5.7074e-16),
    13: (-90.058, 0.00071455, -2.9737e-06, 1.3028e-07, 4.2945e-09, 1.1381e-10, -5.0029e-12, -2.0664e-13, -1.6728e-16, 4.7221e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -12.022, None),  # 1
    (-94.999, 0.631, 1.5891),
    (6.523, 2.24, None),
    (29.728, 1.89, 1.7552),
    (145.061, 7.056, None),  # 5
    (15.372, 2.675, 1.6192),
    (-10.519, 0.2, None),
    (57.054, 5.252, 1.497),
    (-8.393, 0.05, None),
    (-11.409, 0.25, 1.7618),  # 10
    (18.613, 0.165, None),
    (35.218, 1.315, 1.8513),
    (-60.657, 1.05, None),
    (16.289, 6.796, 1.734),
    (23.402, 2.386, None),  # 15
    (-6.045, 0.81, 1.8467),
    (-8.347, 0.2, None),
    (0.0, 0.9, 1.5168),
    (0.0, 0.2, None),  # 19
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
