"""Camera lens, 6 elements, 6.234 mm, f/3.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.288604, -0.0010381, -4.7442e-05, -3.32298e-05, 9.04682e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (8.425, 0.6, 1.60311),  # 1
    (3.146, 4.53, None),
    (4.12, 1.76, 1.49171),
    (-5.799, 1.26, None),
    (0.0, 2.03, None),  # 5
    (-2.441, 0.6, 1.84666),
    (22.473, 0.17, None),
    (-21.746, 2.2, 1.7725),
    (-4.065, 0.2, None),
    (10.759, 2.2, 1.7725),  # 10
    (-16.659, 3.26, None),
    (0.0, 2.2, 1.51633),
    (0.0, 1.002084, None),  # 13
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
