"""Camera lens, 5 elements, 4.8 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    9: (2.221677, -0.0066961822, 0.0004582483, 0.0003851286, -0.00014718713, -3.89594e-05),
    10: (0.08071, 0.00387872, -0.0004004942, 0.0003734137, -6.496614e-05, 7.588872e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-13.11, 0.8, 1.5168),  # 1
    (4.08, 2.91207, None),
    (8.68, 4.53, 1.804),
    (-8.99, 0.3, None),
    (0.0, -0.25, None),  # 5
    (6.94, 2.9, 1.804),
    (-4.2, 0.6, 1.8466),
    (7.95, 1.142021, None),
    (-3.9, 1.8, 1.5119),
    (-2.67, 0.1, None),  # 10
    (0.0, 0.55, 1.5168),
    (0.0, 2.956878, None),  # 12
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
