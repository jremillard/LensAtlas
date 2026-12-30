"""Wide-angle projection lens for a mirror chip, 10.44 mm, F/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.52  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    6: (-0.93112, -4.6266e-06, -1.14156e-09, -4.24318e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (71.9726, 3.5, 1.623),  # 1
    (40.8718, 14.4611, None),
    (81.8907, 2.6, 1.6584),
    (32.2442, 8.408, None),
    (41.8584, 3.5, 1.5305),  # 5
    (18.4308, 110.0, None),
    (124.38, 4.184, 1.7859),
    (-200.246, 6.0929, None),
    (41.5081, 3.5495, 1.713),
    (89.2035, 23.3797, None),  # 10
    (0.0, 0.1693, None),
    (-422.122, 1.0, 1.8061),
    (26.5122, 0.4, None),
    (35.4377, 2.5143, 1.4875),
    (-94.2343, 27.6287, None),  # 15
    (190.474, 1.2, 1.8061),
    (25.9367, 7.9998, 1.4875),
    (-50.6901, 0.2, None),
    (33.9322, 8.3744, 1.497),
    (-49.3424, 4.8284, None),  # 20
    (0.0, 24.0, 1.5168),
    (0.0, 3.5, None),
    (0.0, 3.0, 1.5085),
    (0.0, 0.5, None),  # 24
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
