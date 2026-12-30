"""Projection lens, 5 elements, 9.979 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.5  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.74354, 0.0004497, 5.9283e-05, -1.0369e-05, 9.9968e-07, -4.6539e-08),
    2: (-2.00361, 0.0016677, -7.3787e-05, 6.9476e-06, -5.1297e-07, 2.8092e-08),
    6: (-0.58068, 0.00034004, -1.3671e-05, 3.1281e-06, 2.7801e-07, -4.7868e-09),
    7: (-19.9984, 0.0008013, 6.4856e-05, -1.5541e-05, 2.5029e-06, -1.186e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-2.65806, 2.622283, 1.525279),  # 1
    (-5.08597, 0.1, None),
    (0.0, 0.1, None),
    (10.95166, 1.705105, 1.697426),
    (-16.0621, 0.1, None),  # 5
    (4.002811, 1.594382, 1.525279),
    (9.583605, 0.223399, None),
    (15.72755, 1.006873, 1.845613),
    (4.192296, 7.301892, None),
    (7.563638, 3.156196, 1.563285),  # 10
    (99.50797, 0.380879, None),
    (0.0, 0.4, 1.506903),
    (0.0, 0.306, None),  # 13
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
