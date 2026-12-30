"""Scanner reading lens, 6 elements, 43 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.00196, -1.46168e-07, 8.63897e-10, 1.33465e-12, -2.86779e-14),
    6: (0.00228, -3.2601e-06, 2.31558e-08, -4.11491e-10, -1.0453e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.063, 7.061, 1.816),  # 1
    (102.103, 2.196, 1.84666),
    (34.789, 0.308, None),
    (13.36, 2.33, 1.84666),
    (9.901, 10.181, None),  # 5
    (-8.684, 1.911, 1.84666),
    (-11.103, 0.386, None),
    (-85.916, 2.237, 1.84666),
    (174.694, 5.599, 1.816),
    (-20.432, 27.457, None),  # 10
    (0.0, 0.7, 1.51633),
    (0.0, 1.141756, None),  # 12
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
