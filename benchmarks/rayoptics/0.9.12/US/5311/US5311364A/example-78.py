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
    4: (-0.010867, -9.32056e-07, -1.57828e-09, -2.40019e-10, -7.85481e-12),
    5: (0.008758, 2.70342e-06, 8.33841e-09, -1.18136e-09, -6.47271e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (19.073, 7.226, 1.816),  # 1
    (112.217, 2.406, 1.83485),
    (35.559, 0.402, None),
    (14.608, 2.398, 1.847),
    (10.473, 10.205, None),  # 5
    (-8.552, 1.902, 1.847),
    (-10.868, 0.338, None),
    (-87.39, 2.107, 1.82891),
    (115.106, 5.435, 1.81847),
    (-20.569, 27.1, None),  # 10
    (0.0, 0.7, 1.51633),
    (0.0, 1.153654, None),  # 12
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
