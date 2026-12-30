"""Camera lens, 7 elements, 4.069 mm, f/1.599. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 550.0  # nm
STOP = 6
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (-0.91305, -0.00018232, -2.8001e-05, 6.1391e-06, 4.9933e-07, -3.1914e-07, 4.8583e-08, -3.6304e-09, 1.3739e-10, -2.1064e-12),
    4: (6.6681, 0.00062602, 4.4327e-05, -6.2094e-06, 7.8802e-07, 1.9008e-08, -1.3652e-08, 1.4315e-09, -6.5412e-11, 1.1702e-12),
    13: (-24.107, -0.00013326, -0.0007049, 0.00026658, -7.6403e-05, 1.341e-05, -1.4522e-06, 9.24e-08, -3.1391e-09, 4.3907e-11),
    14: (0.0, 0.0016206, -0.0010695, 0.000237, -3.5316e-05, 3.3865e-06, -2.085e-07, 7.9751e-09, -1.722e-10, 1.6016e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (24.318, 0.8, 1.6511),  # 1
    (4.396, 5.334, None),
    (-7.296, 4.457, 1.7504),
    (-11.995, 0.05, None),
    (7.404, 2.752, 1.744),  # 5
    (-84.809, 1.105, None),
    (9.784, 0.859, 1.4378),
    (-30.568, 0.05, None),
    (8.913, 1.772, 1.6204),
    (-4.703, 0.0, None),  # 10
    (-4.703, 0.5, 1.7552),
    (7.532, 1.044, None),
    (11.264, 5.467, 1.5267),
    (-83.294, 0.5, None),
    (0.0, 0.4, 1.5233),  # 15
    (0.0, 0.4, None),
    (0.0, 0.3, 1.5168),
    (0.0, 0.166, None),  # 18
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
