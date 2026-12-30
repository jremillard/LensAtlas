"""Wide-angle lens, 5 elements, 2.55 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    6: (20.509, -0.12365, 0.064813, -0.09868, 0.082141, -0.034425, 0.0031892),
    7: (-8.4668, 0.012084, -0.039081, 0.024403, -0.0077927, 0.00081691, 0.0),
    8: (1.8098, -0.016384, -0.0073673, 0.0035499, -0.00052956, -2.8953e-21, 0.0),
    9: (-2.2666, -0.00051669, -0.015389, 0.0057379, -0.00042488, -0.00026535, 6.7704e-05),
    10: (-12.151, -0.034387, 6.8952e-05, 0.0029542, -0.00085209, 7.9594e-05, 0.0),
    11: (-4.1697, -0.038451, 0.0099058, -0.0013905, 7.5962e-05, 1.1845e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (153.601, 0.909, 1.729),  # 1
    (2.503, 2.014, None),
    (5.52, 3.259, 1.772),
    (-5.52, 0.075, None),
    (0.0, 0.74, None),  # 5
    (5.837, 0.35, 1.634),
    (1.934, 0.094, None),
    (3.433, 2.174, 1.535),
    (-1.438, 0.224, None),
    (2.121, 0.4, 1.634),  # 10
    (1.103, 1.5, None),
    (0.0, 0.3, 1.516),
    (0.0, 0.858, None),  # 13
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
