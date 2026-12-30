"""Dot projector lens, 2 lenses, 3.25 mm, NA 0.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.783, 0.11124, -0.43057, -0.81028, 9.9211, -46.702, 96.371, -81.338),
    2: (5.2408, 0.65729, -0.9866, 59.24, -626.64, 4416.9, -15872.0, 32887.0),
    3: (2.7881, 0.11759, -0.30969, 24.76, -309.82, 2630.0, -11458.0, 25222.0),
    4: (-0.0511, 0.0041869, -0.0020027, 0.058219, -0.26558, 0.64642, -0.76412, 0.35579),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.9845, 1.3511, 1.53),  # 1
    (1.4806, 0.2723, None),
    (-0.8439, 1.2766, 1.72),
    (-0.9779, 0.05, None),
    (0.0, 1000.0, None),  # 5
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
