"""Two-lens aspheric bar code reader lens, 21.69 mm, f/11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.5672, -9.2056e-05, -2.3176e-08, -3.3119e-07, -1.4369e-09),
    2: (2.8733, -0.00013242, -6.8494e-05, 1.7196e-06, 2.6888e-18),
    4: (2.8733, 0.00013242, 6.8494e-05, -1.7196e-06, -2.6888e-18),
    5: (0.5672, 9.2056e-05, 2.3176e-08, 3.3119e-07, 1.4369e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (5.9845, 3.25, 1.7254),  # 1
    (6.3841, 2.5, None),
    (0.0, 2.5, None),
    (-6.3841, 3.25, 1.7254),
    (-5.9845, 23.493, None),  # 5
    (0.0, 0.7, 1.514),
    (0.0, 0.0, None),  # 7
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
out["f1"] = focal_length(lens)
print(json.dumps(out))
