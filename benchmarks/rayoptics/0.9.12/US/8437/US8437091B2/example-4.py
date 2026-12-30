"""Wide-angle lens, 3 elements, 0.48 mm, f/3.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.024  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-56.4459, -0.159819, -0.0612917, 0.409541, -0.26573),
    2: (-2.06566, 10.1202, -43.787, 354.388, -1337.29),
    3: (-3.44716, 6.40921, -7.62168, 247.696, -1738.69),
    4: (-1.0, 4.53199, 91.7692, -16123.5, 419083.0),
    6: (99.0, -4.01893, -67.838, 1866.86, -12379.8),
    7: (-0.856091, 0.112115, -9.89508, 25.6988, -261.339),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.3092, 0.28, 1.544),  # 1
    (0.20293, 0.296, None),
    (0.3896, 0.409, 1.634),
    (1.95055, 0.041, None),
    (0.0, 0.087, None),  # 5
    (-4.7539, 0.514, 1.544),
    (-0.35784, 0.3, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.223, None),  # 9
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
