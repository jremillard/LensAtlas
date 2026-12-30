"""Miniature camera lens, 6 elements, 4.81 mm, f/2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.33268, -0.010713, 0.024708, -0.049234, 0.048851, -0.021055, 0.0030175, 0.0),
    3: (-89.766, -0.10027, 0.2767, -0.43252, 0.43838, -0.24311, 0.052463, 0.0),
    4: (-63.991, -0.17198, 0.42971, -0.63398, 0.62636, -0.35726, 0.081977, 0.0),
    5: (-23.334, 0.029618, 0.10865, -0.22847, 0.33086, -0.23798, 0.068551, 0.0),
    6: (-90.0, -0.029658, -0.04989, 0.16187, -0.22919, 0.16656, -0.043715, 0.0),
    7: (-1.0, -0.051583, 0.073964, -0.21054, 0.30593, -0.24596, 0.10307, -0.016286),
    8: (1.0, -0.011521, 0.049413, -0.070575, 0.02703, -0.004765, 0.0, 0.0),
    9: (-8.324, -0.051333, 0.069357, -0.068042, 0.024228, -0.0027416, 0.0, 0.0),
    10: (-68.947, 0.050979, -0.086159, 0.048745, -0.026304, 0.0071987, -0.00067221, 0.0),
    11: (-30.724, -0.0031368, 9.5694e-05, -0.010284, 0.0041328, -0.00059196, 2.8822e-05, 0.0),
    12: (-2.3613, -0.16739, 0.060303, -0.011751, 0.0014612, -0.0001191, 5.9063e-06, -1.3574e-07),
    13: (-1.0632, -0.12698, 0.043455, -0.011887, 0.0021387, -0.00023292, 1.3765e-05, -3.3618e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.377, None),  # 1
    (1.739, 0.571, 1.544),
    (12.479, 0.088, None),
    (6.063, 0.25, 1.64),
    (2.549, 0.376, None),  # 5
    (9.732, 0.526, 1.544),
    (-21.981, 0.591, None),
    (-3.462, 0.3, 1.64),
    (-3.704, 0.033, None),
    (4.26, 0.389, 1.544),  # 10
    (3.931, 0.376, None),
    (4.36, 0.958, 1.535),
    (2.081, 0.5, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.303, None),  # 15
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
