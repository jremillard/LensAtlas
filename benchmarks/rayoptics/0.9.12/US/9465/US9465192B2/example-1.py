"""Camera lens, 7 elements, 18.3 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.92  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (3.6575, 7.7887e-05, -3.02515e-06, 1.8397e-07, -4.88835e-09),
    13: (-1.82416, 0.0001794, 5.52949e-06, 4.13662e-08, 8.00503e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (173.168, 0.8, 1.51633),  # 1
    (13.509, 1.93, None),
    (-21.711, 0.84, 1.64769),
    (0.0, 0.1, None),
    (16.633, 0.8, 1.84666),  # 5
    (10.692, 2.26, 1.883),
    (-32.089, 1.51, None),
    (0.0, 0.99, None),
    (14.742, 2.85, 1.883),
    (-8.6, 0.6, 1.68893),  # 10
    (12.507, 1.8, None),
    (-12.811, 1.2, 1.81),
    (-14.06, 10.23566, None),
    (0.0, 1.5, 1.52301),
    (0.0, 1.0, 1.54),  # 15
    (0.0, 1.37, None),
    (0.0, 0.7, 1.5377),
    (0.0, 0.499995, None),  # 18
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
