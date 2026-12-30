"""Telephoto lens, 2 elements, 6.78 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.34  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (-3.6917, 0.0, 0.17133, 0.0, -0.04396, 0.0, -0.00050041, 0.0, 0.0050369),
    2: (-2.4019, 0.0, 0.15806, 0.0, 0.1535, 0.0, -0.044437, 0.0, 0.016781),
    3: (-6.0107, -0.034199, 0.07205, -0.11363, 0.049707, 0.064963, 0.0016065, -0.020051, -0.0039186),
    4: (-14.104, -0.061089, 0.14457, -0.17482, 0.047195, 0.046892, -0.016917, -0.0071234, 0.0037643),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.3694, 1.2, 1.50614),  # 1
    (1.3388, 0.6, None),
    (3.3996, 0.85, 1.50614),
    (5.1383, 3.4, None),
    (0.0, 0.3, 1.5168),  # 5
    (0.0, 0.03452419, None),  # 6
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
