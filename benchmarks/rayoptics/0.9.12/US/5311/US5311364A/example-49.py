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
    3: (0.141786, 4.22518e-07, 5.67333e-09, 1.93463e-10, -1.88519e-13),
    4: (-0.065006, -4.96803e-06, 9.9559e-09, 1.20542e-11, 5.6528e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.182, 7.526, 1.816),  # 1
    (97.062, 2.986, 1.84666),
    (39.594, 0.1, None),
    (16.478, 2.569, 1.84666),
    (10.971, 10.126, None),  # 5
    (-8.805, 2.099, 1.84666),
    (-11.302, 0.1, None),
    (-109.81, 2.171, 1.84666),
    (121.5, 5.292, 1.816),
    (-20.939, 26.704, None),  # 10
    (0.0, 0.7, 1.51633),
    (0.0, 1.134874, None),  # 12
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
