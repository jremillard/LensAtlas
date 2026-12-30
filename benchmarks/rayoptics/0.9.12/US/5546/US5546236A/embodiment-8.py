"""Camera lens, 5 elements, 100 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -7.0423e-09, -6.3984e-11, 2.6951e-13, 4.8715e-16),
    4: (-0.2459, 5.0131e-06, -8.7449e-09, 9.6677e-11, -1.38e-13),
    7: (0.0, 1.9813e-07, -5.7451e-10, -5.2665e-12, 3.8267e-15),
    10: (0.0, 1.3632e-07, -5.611e-10, -2.0035e-13, 1.9542e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (27.943, 8.65, 1.7725),  # 1
    (51.263, 2.07, None),
    (107.215, 2.96, 1.64769),
    (23.308, 3.39, None),
    (38.667, 5.99, 1.83481),  # 5
    (978.66, 2.96, 1.6727),
    (59.397, 4.44, None),
    (0.0, 3.1, None),
    (2217.578, 16.76, 1.7725),
    (-145.025, 62.158676, None),  # 10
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
