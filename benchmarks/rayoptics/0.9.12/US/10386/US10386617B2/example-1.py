"""Camera lens, 21 elements, 397.04 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -2.98432e-12, 3.80158e-16, 1.3967e-21),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (163.684, 12.0, 1.48749),  # 1
    (5575.742, 25.32, None),
    (74.21, 11.84, 1.48749),
    (184.307, 0.2, 1.63387),
    (185.848, 0.0, 1001.0),  # 5
    (185.85, 0.2, 1.69534),
    (185.311, 39.71, None),
    (190.956, 3.2, 1.90366),
    (44.154, 10.3, 1.65412),
    (415.129, 0.4, None),  # 10
    (51.575, 8.7, 1.43875),
    (-2153.626, 2.8, 1.8),
    (49.39, 12.86, None),
    (60.335, 8.0, 1.7552),
    (-83.97, 2.7, 1.83481),  # 15
    (194.944, 5.0, None),
    (0.0, 19.0, None),
    (196.959, 2.1, 1.8081),
    (-88.327, 0.85, 1.83481),
    (35.066, 28.6, None),  # 20
    (34.283, 1.0, 1.92286),
    (28.189, 5.0, 1.51633),
    (-128.509, 3.6, None),
    (99.226, 3.0, 1.8081),
    (-48.266, 0.9, 1.6968),  # 25
    (22.063, 5.25, None),
    (-35.194, 0.9, 1.734),
    (69.278, 3.31, None),
    (50.978, 6.95, 1.738),
    (-24.481, 2.0, 1.92286),  # 30
    (-62.809, 0.2, None),
    (74.818, 7.3, 1.58144),
    (-26.72, 2.36, 1.92286),
    (-47.311, 33.04, None),  # 34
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
