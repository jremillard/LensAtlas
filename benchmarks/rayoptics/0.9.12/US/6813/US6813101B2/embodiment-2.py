"""Camera lens, 2 elements, 2.89 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    2: (-301.0, 0.0, -0.14137, 0.0, 0.11724, 0.0, 0.068958, 0.0, 0.017474),
    3: (1.5855, 0.0, 0.41107, 0.0, -0.49092, 0.0, 0.3665, 0.0, 0.19335),
    4: (-28.6694, 0.0099562, 0.57773, -0.55167, 0.050935, 0.08476, 0.016604, 0.018845, -0.029601),
    5: (299.0, -0.02332, 0.21545, 0.0065725, -0.15041, 0.11021, 0.049791, -0.047642, -0.0097171),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.05, None),  # 1
    (-6.2341, 1.1, 1.50614),
    (-1.4222, 0.25, None),
    (10.3042, 1.1, 1.50614),
    (0.0, 1.59, None),  # 5
    (0.0, 0.8, 1.5168),
    (0.0, 0.01495396, None),  # 7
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
