"""Camera lens, 6 elements, 6 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.42107, 0.00056774, 0.00015518, -5.0419e-06, -1.5842e-07, 1.0388e-07),
    7: (-2.3348, 0.0015768, 7.9947e-05, -3.3498e-05, 5.2856e-06, -2.4338e-07),
    9: (-8.0636, 0.0033642, 8.706e-05, 7.3358e-07, -2.8962e-07, 2.4122e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (9.483, 1.17, 1.492),  # 1
    (3.221, 3.5, None),
    (0.0, 1.0, 1.492),
    (0.0, 3.6, None),
    (9.595, 1.5, 1.72916),  # 5
    (-14.787, 1.0, None),
    (8.889, 3.0, 1.492),
    (-3.478, 1.2, 1.583),
    (108.53, 1.0, None),
    (0.0, 2.8, 1.51633),  # 10
    (0.0, 3.228194, None),  # 11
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
