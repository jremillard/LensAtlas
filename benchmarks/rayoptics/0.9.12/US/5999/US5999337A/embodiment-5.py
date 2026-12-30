"""Camera lens, 6 elements, 5.5 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.0011561, 9.1825e-06, 1.927e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.348, 1.2, 1.6691),  # 1
    (2.85, 1.55, None),
    (8.313, 2.87, 1.84666),
    (12.653, 1.35, None),
    (0.0, 3.08, None),  # 5
    (-16.615, 3.72, 1.741),
    (-6.296, 0.1, None),
    (20.755, 3.68, 1.56384),
    (-6.336, 1.2, 1.84666),
    (-23.152, 0.2, None),  # 10
    (10.991, 2.41, 1.6968),
    (49.036, 3.77, None),
    (0.0, 5.0, 1.51633),
    (0.0, -0.004071144, None),  # 14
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
