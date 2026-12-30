"""Miniature camera lens, 3 elements, 2.06 mm, f/2.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.3011, -0.17816, 1.5867, -14.491, 36.402, -122.68, 0.0, 0.0),
    3: (3.0, -0.69718, -4.0742, 28.152, -63.941, -186.18, 0.0, 0.0),
    4: (3.0, -0.80776, 3.9154, -17.817, 232.42, -888.22, 0.0, 0.0),
    5: (-1.0, -0.19274, 3.0948, 2.458, 65.766, -148.15, 0.0, 0.0),
    6: (-1.0, -1.1958, -3.6069, 24.086, -106.68, 167.81, -479.96, 661.73),
    7: (-12.294, -0.34054, 0.065389, -0.13654, 0.080445, -0.079537, -0.048011, 0.050241),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.085, None),  # 1
    (0.726, 0.371, 1.542),
    (34.877, 0.091, None),
    (-2.915, 0.223, 1.65),
    (47.17, 0.291, None),  # 5
    (-25.718, 0.72, 1.544),
    (2.32, 0.2, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.227, None),  # 9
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
