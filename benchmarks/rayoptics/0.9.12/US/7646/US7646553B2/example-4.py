"""Miniature camera lens, 3 elements, 4.51 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.49535321, 0.0015735059, 0.010387112, -0.005673222, 0.00044033552),
    2: (4.5589316, -0.011100094, 0.011264783, -0.031637528, 0.0083917015),
    4: (-0.69013539, 0.0027347717, -0.17159526, 0.095641349, -0.090838576),
    5: (0.2140806, -0.0090149917, 0.0015387141, -0.0061171216, 0.0016391751),
    6: (-4.9005771, -0.13978512, 0.036893316, -0.0036140114, 0.00011878957),
    7: (-4.2824462, -0.079345867, 0.013482111, -0.0012844399, 6.3484118e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.879, 0.897, 1.6691),  # 1
    (5.181, 0.224, None),
    (0.0, 0.793, None),
    (-3.445, 1.347, 1.5834),
    (-3.371, 0.1, None),  # 5
    (2.137, 0.6, 1.53048),
    (1.323, 0.5, None),
    (0.0, 0.5, 1.5168),
    (0.0, 0.371684, None),  # 9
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
