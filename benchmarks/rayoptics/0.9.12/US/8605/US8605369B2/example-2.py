"""Projection lens, 13 elements, 6.98 mm, f/2.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 0.35  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, 2.5289199e-05, -2.2743114e-08, 9.6480706e-12, -5.985568e-16, 1.1031934e-17, -2.153744e-20, 1.1265646e-23),
    2: (0.0, -2.072531e-05, 1.034622e-07, -6.4665438e-12, -8.9628585e-13, 7.167733e-16, 1.5764003e-18, -1.8233269e-21),
    5: (0.0, -0.00019648251, 4.326279e-07, -1.1243956e-09, 5.0452097e-12, 2.2552433e-14, -4.8455088e-17, -1.0694673e-18),
    6: (0.0, -0.00011192903, -1.7162945e-07, 4.4433463e-09, 1.4977246e-11, -7.9667271e-14, -4.8827854e-16, 9.6113294e-20),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-142.1265, 4.090293, 1.525279),  # 1
    (23.42297, 13.3142, None),
    (67.07086, 2.36738, 1.815999),
    (14.32691, 4.136782, None),
    (18.17428, 1.944964, 1.531131),  # 5
    (13.3652, 4.843956, None),
    (-96.07466, 2.266589, 1.8042),
    (26.57234, 1.920898, None),
    (49.23711, 7.097836, 1.805181),
    (-95.31072, 0.8063903, None),  # 10
    (68.61087, 5.11252, 1.5481),
    (-45.46443, 5.149678, None),
    (281.2653, 7.417814, 1.531719),
    (-27.38266, 8.920428, None),
    (31.84056, 3.31622, 1.532561),  # 15
    (-10.10198, 1.800874, 1.834),
    (21.54554, 0.7624864, None),
    (14.96408, 2.890841, 1.517419),
    (-12.90413, 0.256056, None),
    (32.80563, 2.982972, 1.531722),  # 20
    (-8.423573, 0.8866409, 1.701542),
    (14.73699, 0.8969876, None),
    (23.49188, 3.856434, 1.487489),
    (-16.13902, 21.21881, None),
    (0.0, 1.05, 1.516798),  # 25
    (0.0, 1.1, None),  # 26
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
