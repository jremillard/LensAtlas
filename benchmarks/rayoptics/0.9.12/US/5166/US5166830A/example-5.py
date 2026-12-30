"""Two-lens aspheric bar code reader lens, 17.5 mm, f/6.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.87  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (2.5552, 6.7265e-05, -1.1463e-05, -2.6116e-06, -1.0033e-07),
    4: (2.5552, -6.7265e-05, 1.1463e-05, 2.6116e-06, 1.0033e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.709, 2.8, 1.7254),  # 1
    (10.3507, 0.7, None),
    (0.0, 0.7, None),
    (-10.3507, 2.8, 1.7254),
    (-7.709, 25.462, None),  # 5
    (0.0, 0.8, 1.505),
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
