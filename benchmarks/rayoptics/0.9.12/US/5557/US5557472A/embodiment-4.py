"""Camera lens, 8 elements, 12.3 mm, f/0.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.61  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, -7.307e-05, -4.815e-07, -8.4666e-10, -3.6606e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (17.42, 6.86, 1.834),  # 1
    (166.09, 0.3, None),
    (31.253, 1.9, 1.56732),
    (13.785, 1.79, None),
    (21515.462, 2.13, 1.51742),  # 5
    (7.087, 4.34, None),
    (-5.881, 2.51, 1.84666),
    (-7.952, 3.25, None),
    (-42.846, 1.5, 1.84666),
    (16.143, 7.59, 1.741),  # 10
    (-18.975, 0.71, None),
    (14.937, 8.03, 1.48749),
    (-147.442, 3.47, None),
    (18.582, 4.75, 1.59015),
    (-37.278, 5.0, None),  # 15
    (0.0, 6.0, 1.49782),
    (0.0, -0.006359, None),  # 17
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
