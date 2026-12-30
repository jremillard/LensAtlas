"""Camera lens, 9 elements, 17.5 mm, f/2.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.87  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.347, 4.05e-05, 8.163e-07, -6.62e-10, 2.008e-10, 0.0),
    17: (0.0, 8.836e-05, -1.803e-07, 1.093e-08, -1.094e-10, 4.348e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (17.74, 0.9, 1.4875),  # 1
    (8.08, 5.4, None),
    (-18.54, 0.8, 1.72),
    (-121.68, 0.1, None),
    (25.25, 3.0, 1.883),  # 5
    (-19.77, 0.2, None),
    (-17.74, 0.8, 1.8467),
    (-32.72, 2.2, None),
    (0.0, 4.44, None),
    (20.5, 4.3, 1.883),  # 10
    (-13.27, 0.8, 1.6129),
    (32.41, 3.2, None),
    (-12.68, 0.8, 1.8467),
    (48.44, 3.4, 1.883),
    (-22.19, 0.1, None),  # 15
    (-166.28, 2.1, 1.854),
    (-26.3, 13.07, None),
    (0.0, 2.5, 1.5168),
    (0.0, 0.464918, None),  # 19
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
