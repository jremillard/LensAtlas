"""Projection lens, 7 elements, 1 mm, f/1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    3: (0.0, -0.047473, 0.24976, -0.66311, 1.1035, -0.23406, -0.84397, -0.44497, 0.64523, 1.3249, 0.34912, -1.8105, 0.18501),
    4: (0.0, -0.018601, -0.23847, 0.7407, -1.3877, 0.31751, 1.0491, 0.16945, -1.772, -2.2983, 1.9805, 8.4736, -8.8891),
    14: (0.0, 0.0, 0.013495, -0.12666, 0.11732, 0.0015499, -0.056861, -0.03833, 0.051424, 0.0080216, 0.013279, 0.0030333, 0.0024916),
    15: (0.0, 0.0, 0.038096, -0.089105, 0.040479, 0.068813, -0.071902, -0.03515, 0.054687, 0.011125, 0.0099649, 0.0030411, 0.0022449),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.537, 0.09, 1.5163),  # 1
    (0.949, 0.26, None),
    (1.895, 0.13, 1.491),
    (0.915, 1.23, None),
    (0.0, 0.15, None),  # 5
    (1.734, 0.25, 1.7234),
    (-9.756, 1.3, None),
    (-0.973, 0.05, 1.7847),
    (3.14, 0.02, None),
    (4.255, 0.43, 1.5163),  # 10
    (-1.179, 0.05, None),
    (3.149, 0.45, 1.5163),
    (-1.922, 0.06, None),
    (1.947, 0.34, 1.491),
    (0.0, 0.6, None),  # 15
    (0.0, 1.54, 1.5163),
    (0.0, -0.01583039, None),  # 17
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
