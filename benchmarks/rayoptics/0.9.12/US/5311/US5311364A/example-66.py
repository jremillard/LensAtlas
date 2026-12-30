"""Scanner reading lens, 6 elements, 43 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.640355, 2.04058e-06, -1.10226e-08, -9.86561e-11, 1.31621e-12),
    7: (-0.014549, 5.67421e-06, -2.1419e-08, 7.4118e-10, -2.73448e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.472, 6.917, 1.816),  # 1
    (138.738, 2.257, 1.80306),
    (38.432, 0.1, None),
    (15.562, 2.784, 1.847),
    (10.784, 9.827, None),  # 5
    (-9.904, 2.149, 1.847),
    (-13.391, 0.1, None),
    (-99.262, 2.177, 1.80758),
    (90.038, 5.414, 1.82866),
    (-20.73, 27.95, None),  # 10
    (0.0, 0.7, 1.51633),
    (0.0, 1.102072, None),  # 12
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
