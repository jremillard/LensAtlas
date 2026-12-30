"""Miniature camera lens, 4 elements, 2.95 mm, f/0.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.5738, -0.0277, 0.043, -0.06655, 0.05758, -0.02724, 0.00632, -0.00061),
    2: (-2.23, -0.08218, 0.02123, 0.02339, -0.01584, 0.00238, 0.00015, -5e-05),
    3: (-5.729, 0.00755, -0.1605, 0.1358, -0.05344, 0.01445, -0.00278, 0.00025),
    4: (-1.245, 0.0181, -0.1882, 0.1071, -0.00916, -0.0138, 0.00597, -0.00078),
    5: (92.09, 0.2166, -0.2283, 0.168, -0.09043, 0.02967, -0.00407, -3e-05),
    6: (-24.96, -0.01075, -0.06222, 0.1896, -0.2039, 0.1097, -0.0289, 0.00294),
    7: (-1.159, -0.05739, -0.03244, 0.00672, 0.00184, -0.00045, -1.7e-06, -1.7e-14),
    8: (-0.9965, 0.01652, -0.1168, 0.06639, -0.02008, 0.00356, -0.00034, 1e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.196, 0.72, 1.6174),  # 1
    (2.0, 0.255, None),
    (1.653, 0.542, 1.5354),
    (2.479, 0.436, None),
    (84.0, 0.646, 1.5354),  # 5
    (-2.976, 0.1, None),
    (1.22, 0.539, 1.5354),
    (1.268, 0.662, None),
    (0.0, 0.221, 1.5084),
    (0.0, 0.511, None),  # 10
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
