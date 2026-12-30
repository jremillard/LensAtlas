"""Camera lens, 4 elements, 4.4 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.537, 0.0003842, 0.00019894, -3.994e-06, -5.5331e-07, 8.6849e-08),
    7: (-2.347, 0.0004072, -2.0387e-07, -6.1365e-06, 2.4965e-06, -1.3595e-07),
    9: (-8.0636, -0.00024983, 3.1886e-05, -1.7697e-05, 3.2666e-06, -1.9698e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (16.473, 1.17, 1.492),  # 1
    (3.337, 8.42, None),
    (0.0, 1.0, 1.492),
    (0.0, 3.6, None),
    (14.526, 1.5, 1.72916),  # 5
    (-10.93, 1.0, None),
    (10.0, 3.0, 1.492),
    (-3.2, 1.2, 1.583),
    (200.0, 1.0, None),
    (0.0, 2.8, 1.51633),  # 10
    (0.0, 3.806299, None),  # 11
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
