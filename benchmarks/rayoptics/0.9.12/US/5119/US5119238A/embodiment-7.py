"""Endoscope objective F/2.268, field 153.1 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    10: (-1.0224, -0.0021875, 0.0036823, -4.8693e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (6.1304, 0.6359, 1.883),  # 1
    (1.1526, 0.8744, None),
    (-7.8935, 0.7631, 1.8335),
    (-2.9285, 0.3816, None),
    (0.0, 0.0477, None),  # 5
    (0.0, 1.3355, 1.72916),
    (-1.5517, 0.4769, 1.8335),
    (-4.186, 0.159, None),
    (0.0, 1.5103, 1.56384),
    (-1.8219, 0.318, None),  # 10
    (4.2353, 2.2258, 1.72916),
    (-2.5835, 1.0334, 1.8335),
    (0.0, 0.05734144, None),  # 13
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
out["image_height"] = None  # this program cannot calculate it
print(json.dumps(out))
