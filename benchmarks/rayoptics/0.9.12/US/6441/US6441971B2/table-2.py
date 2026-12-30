"""Compact digital camera lens, one glass and two plastic lenses, f = 4.2 mm, f/2.5, front lens of C-ZLAF2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -0.055969229, -0.016164047, 0.034963476, -0.021598842),
    5: (-22.34914, 0.0, 0.0, 0.0, 0.0),
    6: (-5.091541, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -0.011453885, -0.0023845294, 0.00033512568, -5.3608643e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -2.73584e-05, None),  # 1
    (2.058406, 0.7793137, 1.80279),
    (2.883771, 0.7532283, None),
    (3.696814, 0.6999906, 1.4917),
    (2.186806, 0.4870961, None),  # 5
    (1.645422, 1.198582, 1.4917),
    (3.544696, 0.3318456, None),
    (0.0, 0.55, 1.5168),
    (0.0, 0.5, None),  # 9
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
