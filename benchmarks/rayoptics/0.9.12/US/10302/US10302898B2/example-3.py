"""Camera lens, 13 elements, 34.928 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    20: (0.0, 1.76919e-06, 1.97882e-09, -5.72553e-12, 2.47498e-14, 0.0),
    21: (0.0, 5.39507e-06, 6.00518e-09, -1.63658e-11, 5.85953e-14, 0.0),
    24: (0.0, -5.39449e-06, 1.64107e-09, 1.05226e-11, 3.32679e-14, 0.0),
    25: (0.0, -4.64267e-06, 3.20482e-10, 3.9058e-11, -5.8373e-14, 1.5608e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (262.077, 3.2, 1.618),  # 1
    (32.284, 22.99, None),
    (-31.141, 3.2, 1.8052),
    (59.02, 11.86, 1.7725),
    (-47.34, 0.3, None),  # 5
    (107.712, 8.39, 1.9229),
    (-91.206, 0.3, None),
    (48.513, 5.96, 1.8042),
    (121.143, 1.13, None),
    (99.753, 7.09, 1.497),  # 10
    (-86.62, 2.4, 1.7847),
    (174.957, 4.44, None),
    (0.0, 1.54, None),
    (36.561, 1.6, 1.8467),
    (23.422, 14.1, None),  # 15
    (55.047, 2.66, 1.7234),
    (-2526.037, 4.5, None),
    (-30.592, 1.3, 1.8052),
    (175.456, 2.18, None),
    (138.556, 7.0, 1.7308),  # 20
    (-28.448, 3.48, None),
    (412.068, 1.6, 1.8467),
    (52.964, 1.55, None),
    (61.068, 5.24, 1.8074),
    (-189.472, 23.48, None),  # 25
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
