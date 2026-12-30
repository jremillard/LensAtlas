"""Camera lens, 7 elements, 7.71 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.39  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (28.22, 0.00169, -5.5e-06, 9.682e-07, 4.12e-08),
    13: (-22.54, 0.00109, 7.34e-05, -2.45e-06, 9.66e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (10.4, 1.0, 1.67),  # 1
    (4.92, 6.39, None),
    (-6.31, 0.8, 1.69),
    (100.0, 2.94, 1.74),
    (-7.97, 0.1, None),  # 5
    (0.0, 0.1, None),
    (10.44, 2.1, 1.72),
    (-48.88, 2.61, None),
    (10.34, 4.0, 1.5),
    (-6.78, 0.8, 1.78),  # 10
    (15.3, 1.88, None),
    (-100.0, 1.8, 1.81),
    (-12.57, 1.0, None),
    (0.0, 0.7, 1.52),
    (0.0, 3.78, None),  # 15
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
