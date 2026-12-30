"""Camera lens, 13 elements, 13 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.65  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.3192e-06, 1.95593e-10, -3.74324e-13, 1.44546e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (147.341, 4.0, 1.64),  # 1
    (32.584, 13.145, None),
    (41.808, 3.0, 1.64),
    (31.301, 10.825, None),
    (76.838, 5.0, 1.80518),  # 5
    (154.018, 0.2, None),
    (101.77, 2.5, 1.7725),
    (20.599, 5.525, None),
    (25.164, 9.624, 1.7552),
    (152.475, 1.5, None),  # 10
    (0.0, 1.8, 1.51633),
    (0.0, 0.5, None),
    (14.142, 1.0, 1.883),
    (7.486, 3.0, None),
    (26.776, 5.891, 1.7552),  # 15
    (43.727, 7.0, 1.51633),
    (-10.62, 2.5, None),
    (-25.398, 4.788, 1.7552),
    (-915.785, 1.0, None),
    (-24.503, 1.0, 1.883),  # 20
    (36.421, 5.0, 1.48749),
    (-13.504, 0.1, None),
    (62.0, 4.5, 1.7725),
    (-37.307, 36.5, None),  # 24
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
out["bf"] = focus(lens)
print(json.dumps(out))
