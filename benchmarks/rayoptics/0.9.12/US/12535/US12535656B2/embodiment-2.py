"""Infrared projection lens of three plastic lenses, f/2.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 940.0  # nm
STOP = 1
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-36.754, 0.042437, -1.5496, 10.377, -36.217, 62.83, -42.699),
    3: (0.90959, 0.030633, -0.1492, 0.44256, -0.47628, 0.24742, 0.040845),
    4: (-0.85075, -0.0094484, -0.1555, 0.853, -1.5511, 1.4631, -0.47883),
    5: (-1.0284, 0.012979, -0.070157, 0.11374, -0.099187, 0.042397, -0.0066439),
    6: (-6.3168, 0.039146, -0.013213, 0.00059197, 0.00082005, -0.00019361, 1.3332e-05),
    7: (55.82, -0.041378, 0.03503, -0.017805, 0.0049129, -0.0006802, 3.7468e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.129, None),  # 1
    (-7.232, 1.012, 1.5345),
    (-1.491, 0.572, None),
    (-0.621, 0.949, 1.5345),
    (-0.998, 0.041, None),  # 5
    (2.999, 1.797, 1.5345),
    (-18.676, 1.829, None),  # 7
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["image"] = focus(lens)
print(json.dumps(out))
