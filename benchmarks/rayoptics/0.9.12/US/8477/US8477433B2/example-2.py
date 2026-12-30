"""Miniature camera lens, 4 elements, 3.22 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-0.867674, 0.0647311, -0.200332, 1.01103, -2.88516, 4.77706, -5.96143, 0.289704, 0.0, 0.0),
    3: (-5.05133, 0.0203693, -0.425502, 0.921331, -2.46197, 4.09522, -8.53466, 0.724564, 0.0, 0.0),
    4: (90.0, 0.107226, -0.533186, 1.68294, -3.78669, 3.09984, -3.65278, 4.40512, 0.0, 0.0),
    5: (7.62993, 0.192016, -0.647594, 2.68815, -5.70332, 6.33004, -3.781, 2.09276, 0.0, 0.0),
    6: (-90.0, -0.0965199, 0.238002, -0.473006, 0.517934, -0.342032, 0.131438, -0.0271254, 0.0, 0.0),
    7: (-3.09269, -0.293402, 0.747347, -1.1247, 0.959252, -0.457397, 0.114914, -0.0118371, 0.0, 0.0),
    8: (-0.22522, -0.73171, 1.7604, -2.75643, 2.67614, -1.62984, 0.625352, -0.14667, 0.0191964, -0.0010744),
    9: (-16.3366, 0.0199368, -0.150675, 0.16945, -0.11021, 0.0444513, -0.0112963, 0.00175778, -0.000153369, 5.75098e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.089, None),  # 1
    (1.37185, 0.464, 1.544),
    (-13.8045, 0.04, None),
    (-8.7968, 0.275, 1.634),
    (4.1102, 0.762, None),  # 5
    (-55.4222, 0.862, 1.544),
    (-1.19195, 0.305, None),
    (-3.8239, 0.33, 1.53),
    (1.31914, 0.3, None),
    (0.0, 0.3, 1.516),  # 10
    (0.0, 0.313, None),  # 11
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
