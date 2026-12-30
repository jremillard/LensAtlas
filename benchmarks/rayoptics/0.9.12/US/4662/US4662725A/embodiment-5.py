"""Wide endoscope objective F/2.374 with an aspheric surface in front. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    4: (-1.0, -0.0011001, 0.00017844),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.5512, 0.8091, 1.883),  # 1
    (4.2225, 0.9277, None),
    (5.9331, 0.7551, 1.49109),
    (1.7136, 1.1327, None),
    (4.315, 1.1866, 1.80518),  # 5
    (-10786.4078, 0.4315, 1.7725),
    (3.3104, 3.5548, None),
    (-1.5102, 1.0787, 1.8061),
    (-1.9929, 0.3776, None),
    (0.0, 0.7704, 1.51633),  # 10
    (0.0, 1.541, None),
    (-23.212, 0.6164, 1.78472),
    (7.7327, 1.541, 1.6968),
    (-4.6245, 0.3082, None),
    (5.0791, 2.0032, 1.58913),  # 15
    (-3.6013, 0.6164, 1.78472),
    (-7.7928, 3.618507, None),  # 17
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
