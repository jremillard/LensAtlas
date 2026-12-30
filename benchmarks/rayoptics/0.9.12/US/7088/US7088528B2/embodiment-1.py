"""Miniature camera lens, 2 elements, 3.88 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11
    1: (-4.0745, -0.0018805, 0.21433, -0.0021934, -0.084643, -0.00076625, -0.005516, -5.2935e-05, 0.0078333, -1.562e-07),
    2: (-8.8053, -0.00014739, 0.13597, -0.0089841, 0.11562, 0.0011486, -0.062875, 0.00028489, 0.01484, 7.2171e-07),
    3: (-5.8078, -0.0063892, 0.033547, -0.073035, 0.0047785, 0.013592, 0.0039501, -0.0051694, 0.001236, 0.0),
    4: (-13.813, 0.013748, 0.11463, -0.16157, 0.018012, 0.0424, -0.012415, -0.005754, 0.0022176, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.3593, 1.07, 1.49023),  # 1
    (2.0342, 0.77, None),
    (1.9183, 0.76, 1.49023),
    (2.7125, 1.47, None),
    (0.0, 0.3, 1.5168),  # 5
    (0.0, -0.001958, None),  # 6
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
