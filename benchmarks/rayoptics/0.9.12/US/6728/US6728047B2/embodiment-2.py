"""Miniature camera lens, 4 elements, 5.57 mm, f/2.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.21832, -0.000248444, -8.09353e-05, -3.51579e-05, 0.0),
    4: (-4.61235, -0.0205741, 0.00822552, -0.000577396, 8.45855e-07),
    5: (-0.95113, 0.0195794, -0.00129789, 0.000606428, -3.48617e-05),
    6: (-3.91138, -0.00055552, -0.00049999, 9.67272e-06, -2.66025e-06),
    7: (-3.84222, -0.002852, 0.000164492, -6.64256e-05, 2.40727e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.67, 2.53, 1.6935),  # 1
    (-3.979, 0.5, 1.84666),
    (-19.768, 0.72, None),
    (-1.791, 1.16, 1.492),
    (-1.847, 0.15, None),  # 5
    (2.085, 1.1, 1.492),
    (1.689, 1.49, None),
    (0.0, 0.7, 1.51633),
    (0.0, 0.348396, None),  # 9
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
