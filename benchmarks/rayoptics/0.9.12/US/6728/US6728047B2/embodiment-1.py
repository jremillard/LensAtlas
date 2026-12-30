"""Camera lens, 4 elements, 5.57 mm, f/2.57. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-4.25263, -0.0202582, 0.00767839, -0.000613225, -2.27421e-05),
    5: (-0.425938, 0.00590005, 0.00441089, -0.00017451, 6.98329e-06),
    6: (-2.25148, -0.00640257, 0.000687751, -4.77388e-05, 4.36413e-07),
    7: (-1.52466, -0.0201441, 0.00249116, -0.000182733, 4.16662e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.72, 2.09, 1.58913),  # 1
    (-3.72, 0.5, 1.84666),
    (-10.614, 0.65, None),
    (-1.802, 1.37, 1.492),
    (-2.351, 0.15, None),  # 5
    (1.793, 1.03, 1.492),
    (1.739, 1.64, None),
    (0.0, 0.7, 1.51633),
    (0.0, 0.360578, None),  # 9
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
