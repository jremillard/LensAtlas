"""Camera lens, 7 elements, 4.005 mm, f/1.508. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 550.0  # nm
STOP = 6
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    3: (0.027499, -0.00022409, -1.9396e-05, 9.33e-06, -1.7869e-06, 2.0852e-07, -1.4979e-08, 6.4838e-10, -1.5335e-11, 1.505e-13),
    4: (52.196, 0.00020747, 2.3501e-05, -3.9861e-06, 6.6511e-07, -6.7162e-08, 4.2699e-09, -1.6452e-10, 3.5091e-12, -3.1103e-14),
    13: (-77.727, 0.0041713, -0.0015417, 0.00029134, -4.1352e-05, 3.9143e-06, -2.4279e-07, 9.5359e-09, -2.1379e-10, 2.0686e-12),
    14: (-496.55, -0.00097873, -0.00026313, 7.1612e-05, -1.3213e-05, 1.5285e-06, -1.1084e-07, 4.9057e-09, -1.2045e-10, 1.2538e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (23.041, 1.559, 1.883),  # 1
    (4.62, 4.712, None),
    (-8.99, 5.0, 1.7504),
    (-36.283, 0.1, None),
    (17.952, 2.828, 1.883),  # 5
    (-18.67, 1.636, None),
    (8.908, 3.522, 1.4378),
    (-15.24, 0.11, None),
    (7.214, 2.58, 1.497),
    (-9.646, 0.0, None),  # 10
    (-9.646, 0.7, 1.8081),
    (9.587, 1.256, None),
    (10.996, 3.213, 1.5267),
    (-179.802, 0.5, None),
    (0.0, 0.5, 1.5233),  # 15
    (0.0, 0.9, None),
    (0.0, 0.5, 1.5168),
    (0.0, 0.987, None),  # 18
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
