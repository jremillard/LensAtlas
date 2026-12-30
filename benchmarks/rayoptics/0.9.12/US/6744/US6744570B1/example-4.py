"""Miniature camera lens, 4 elements, 5.457 mm, f/3.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.38046, 0.0060178, -0.0012105, 0.00086233, -0.00015712),
    2: (-15.0, 0.015001, -0.0053033, 0.0012331, -0.00029962),
    4: (0.1867, -0.037808, -0.076004, 0.079954, -0.014867),
    5: (-0.74145, 0.00051279, -0.0023878, -0.0021119, 0.0031651),
    6: (-0.30076, -0.037699, 0.016425, -0.00053665, -0.00077077),
    8: (0.0, 0.00022716, 0.0010393, 3.4646e-06, -4.2799e-06),
    9: (-6.6964, -0.02681, 0.0032076, -0.00037062, 1.7192e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.253, 1.288, 1.48749),  # 1
    (-86.056, 0.579, None),
    (0.0, 1.036, None),
    (-2.672, 1.199, 1.53048),
    (-1.179, 0.1, None),  # 5
    (-4.423, 1.022, 1.5834),
    (-7.099, 0.2, None),
    (-6.526, 0.956, 1.53048),
    (2.573, 0.5, None),
    (0.0, 0.5, 1.5168),  # 10
    (0.0, 0.398552, None),  # 11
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
