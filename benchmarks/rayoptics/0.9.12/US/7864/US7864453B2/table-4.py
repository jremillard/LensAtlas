"""Camera lens, 16 elements, 14.36 mm, f/2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.72  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 8.26783e-06, -4.81914e-10, -2.29564e-12, 6.89174e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (43.774, 3.31, 1.7725),  # 1
    (27.504, 9.72, None),
    (65.547, 6.85, 1.6935),
    (66.29, 0.15, None),
    (36.851, 2.0, 1.7725),  # 5
    (15.83, 8.23, None),
    (67.88, 1.8, 1.7725),
    (17.48, 8.5, None),
    (48.015, 2.5, 1.7725),
    (15.619, 8.0, 1.78472),  # 10
    (-173.302, 2.51, None),
    (84.734, 8.0, 1.48749),
    (-12.822, 1.2, 1.84666),
    (-17.27, 3.78, None),
    (-24.481, 1.5, 1.883),  # 15
    (-37.533, 1.0, None),
    (0.0, 1.03, None),
    (35.425, 9.0, 1.48749),
    (-20.0, 1.5, 1.883),
    (56.19, 0.78, None),  # 20
    (-150.273, 1.2, 1.84666),
    (29.831, 5.32, 1.48749),
    (-20.221, 0.15, None),
    (79.247, 2.0, 1.69591),
    (-306.35, 0.2, 1.5825),  # 25
    (104.129, 6.23, 1.6779),
    (-28.878, 38.52, None),  # 27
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
