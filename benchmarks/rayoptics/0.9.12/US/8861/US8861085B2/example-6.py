"""Camera lens, 10 elements, 24.5 mm, f/2.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 7.32644e-07, -6.31619e-08, 4.0631e-10, -1.8951e-12),
    20: (0.0, -2.72628e-05, 7.14587e-08, -1.82055e-09, 1.03238e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (63.729, 3.73, 1.51633),  # 1
    (154.249, 0.1, None),
    (67.16, 2.03, 1.744),
    (22.414, 3.97, None),
    (52.136, 3.57, 1.6516),  # 5
    (-452.984, 0.2, None),
    (31.951, 1.59, 1.60738),
    (11.308, 7.54, None),
    (-33.378, 2.5, 1.58313),
    (-46.627, 1.42, None),  # 10
    (30.194, 7.69, 1.84666),
    (85.014, 2.99, None),
    (0.0, 1.0, None),
    (522.202, 2.89, 1.7725),
    (-23.193, 3.64, None),  # 15
    (-15.762, 1.8, 1.80518),
    (133.163, 0.45, None),
    (859.482, 3.2, 1.72916),
    (-19.477, 0.15, None),
    (-34.964, 2.54, 1.58313),  # 20
    (-17.848, 37.9, None),  # 21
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
