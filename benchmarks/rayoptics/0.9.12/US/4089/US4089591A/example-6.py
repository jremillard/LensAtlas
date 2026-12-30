"""Camera lens, 8 elements, 1 mm, f/1.21. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    8: (-1.0, -1.2093393, -1.4253367),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (15.57624, 0.057607, 1.62299),  # 1
    (0.97577, 0.597141, None),
    (1.42875, 0.271172, 1.78831),
    (-3.96903, 0.00562, None),
    (0.98993, 0.321753, 1.78831),  # 5
    (-2.34756, 0.160174, 1.7283),
    (0.76948, 0.244476, None),
    (-3.69407, 0.061822, 1.60859),
    (1.87809, 0.147529, None),
    (-0.73689, 0.044961, 1.7847),  # 10
    (1.83793, 0.185465, 1.78831),
    (-0.74765, 0.00281, None),
    (1.50255, 0.122238, 1.78831),
    (-2.10716, 0.73146, None),  # 14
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
