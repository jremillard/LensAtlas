"""Wide endoscope objective F/2.588 with an aspheric surface in front. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6
    3: (-2.0, 0.016225, 0.050809, 3.4471e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.4865, 0.5982, 1.883),  # 1
    (2.0438, 0.5483, None),
    (0.0, 1.1066, 1.49109),
    (1.0614, 1.7035, None),
    (1.7151, 0.2157, 1.7859),  # 5
    (1.4071, 0.6995, None),
    (-1.5783, 0.5555, 1.8061),
    (-1.4248, 0.0014, None),
    (0.0, 0.0598, None),
    (-6.9401, 1.2961, 1.58913),  # 10
    (-1.2921, 1.2462, 1.66998),
    (-4.5383, 1.6131, None),
    (42.6826, 1.1465, 1.8061),
    (-5.2183, 0.1495, None),
    (4.2412, 1.8943, 1.60311),  # 15
    (-4.2412, 0.5982, 1.80518),
    (7.0478, 2.4845, None),
    (0.0, 0.6979, 1.56384),
    (0.0, 0.2364545, None),  # 19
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
                coefs=[*terms],  # starts with r^2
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
