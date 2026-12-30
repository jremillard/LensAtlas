"""Camera lens, 10 elements, 1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-1.0, 0.1637834, 0.001279149, 0.0001687399, 2.49306e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.7549, 0.1224, 1.691),  # 1
    (1.171, 0.5516, None),
    (3.532, 0.2765, 1.8052),
    (-317.02, 0.003, None),
    (2.462, 0.0744, 1.713),  # 5
    (0.8898, 0.4677, None),
    (-5.0772, 0.8062, 1.713),
    (-0.8937, 0.0656, 1.5731),
    (-2.9405, 0.1064, None),
    (1.0377, 0.0546, 1.691),  # 10
    (0.6213, 0.2085, None),
    (0.9028, 0.6039, 1.5481),
    (-1.0353, 0.1531, None),
    (-1.0857, 0.4305, 1.7847),
    (3.6924, 0.0591, None),  # 15
    (-2.2744, 0.1046, 1.5038),
    (-0.8466, 0.0027, None),
    (-2.6585, 0.1112, 1.6127),
    (-1.0537, 1.862, None),  # 19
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
