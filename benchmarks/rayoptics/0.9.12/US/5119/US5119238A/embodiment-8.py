"""Endoscope objective F/2.271, field 152.9 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    10: (-2.0132, 0.0050514, 0.0020009, 4.771e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (10.3436, 0.6343, 1.883),  # 1
    (1.2606, 1.0307, None),
    (0.0, 0.8721, 1.8335),
    (-2.6133, 0.3806, None),
    (0.0, 0.3171, None),  # 5
    (-3.0192, 0.4599, 1.8335),
    (8.2901, 1.2527, 1.72916),
    (-2.3516, 0.1586, None),
    (4.8681, 2.0456, 1.56384),
    (-2.2238, 0.3171, None),  # 10
    (10.2453, 1.7919, 1.72916),
    (-2.5498, 0.717, 1.8335),
    (0.0, 0.07361097, None),  # 13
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
