"""Projection lens for a television tube, 65.9831 mm, F/1.0055. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-8.21038, 1.5942e-07, -4.17483e-09, 1.31097e-12, 6.48622e-17),
    2: (-2.816124, 2.37888e-07, -1.70578e-09, 1.83921e-13, 3.38065e-16),
    5: (1.08905, -2.20686e-06, 1.28304e-09, 8.05101e-13, -9.55977e-17),
    6: (-5.422146, 1.0331e-06, 1.0498e-09, 7.33517e-14, 1.21302e-15),
    9: (0.995996, -1.5484e-05, 3.69942e-08, -5.21292e-11, 3.0678e-14),
    10: (0.1, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (79.8528, 5.17, 1.492),  # 1
    (115.4313, 15.2235, None),
    (268.6895, 12.54, 1.517),
    (-84.1134, 0.2278, None),
    (53.6743, 4.4, 1.492),  # 5
    (53.182, 9.7429, None),
    (91.9917, 12.22, 1.517),
    (-116.1214, 27.872, None),
    (-43.7656, 3.3, 1.492),
    (-38.0, 10.0, 1.487),  # 10
    (0.0, 13.1, 1.551),
    (-350.0, 0.0, None),  # 12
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
