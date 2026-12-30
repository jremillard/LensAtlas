"""Miniature camera lens, 6 elements, 3.11 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-20.0, -0.00821612, -0.207766, 0.175482, -0.552276, 0.265395, -0.00901784),
    3: (0.431301, -0.132051, -0.154855, 0.0850588, 0.0234028, -0.115848, 0.0289843),
    4: (3.0, -0.0541573, -0.220397, 0.413782, -0.6373, 0.944473, -0.503563),
    5: (-16.8749, 0.0123465, -0.0424505, 0.130176, -0.36944, 0.387016, -0.131105),
    6: (-14.0273, -0.0800814, -0.0214315, 0.254752, -0.310802, 0.127767, 0.0),
    7: (3.0, -0.0606045, -0.122158, 0.128985, -0.0776886, 0.018711, 0.0),
    8: (25.0887, 0.0564813, 0.0624027, -0.235509, 0.275929, -0.181762, 0.0509291),
    9: (-20.0, -0.13675, 0.00497733, 0.0262172, 0.00908476, -0.00577889, 0.0),
    10: (0.848354, -0.0463454, 0.00144556, -0.00060647, 0.00359554, -0.00182244, 0.0),
    11: (-5.42491, 0.0541744, 0.126532, -0.128553, 0.0635009, -0.0179541, 0.00217995),
    12: (-1.0, -0.114598, -0.0203441, 0.0335986, -0.00597963, -0.00161104, 0.000444866),
    13: (-4.54296, -0.0905719, 0.0314118, -0.00932199, 0.00196211, -0.00028473, 1.55268e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.088, None),  # 1
    (3.1694, 0.585, 1.583),
    (-2.61069, 0.137, None),
    (-10.4321, 0.265, 1.634),
    (2.66922, 0.129, None),  # 5
    (2.35434, 0.376, 1.535),
    (3.5205, 0.27, None),
    (-5.71, 0.28, 1.583),
    (5.3001, 0.1, None),
    (2.89333, 0.678, 1.535),  # 10
    (-0.67766, 0.08, None),
    (3.9758, 0.3, 1.535),
    (0.5215, 0.7, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.29, None),  # 15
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
