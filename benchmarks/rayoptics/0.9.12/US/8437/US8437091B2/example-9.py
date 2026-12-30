"""Wide-angle lens, 3 elements, 0.49 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.024  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.01406, -1.83394, 0.630877, 0.56459, -0.325075),
    2: (-1.55442, 14.3979, -84.692, 99.5818, 237.775),
    3: (-1.55535, -0.101493, -33.6028, 364.894, -1762.15),
    4: (-1.0, -1.38393, -3.73923, 26.9847, -58.9204),
    6: (-1.0, -6.68776, 210.508, -10300.3, 111129.0),
    7: (-0.768295, -0.249916, 20.2411, -165.42, 89.0514),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.34159, 0.265, 1.583),  # 1
    (0.14609, 0.654, None),
    (0.85356, 0.397, 1.634),
    (-0.98035, 0.056, None),
    (0.0, 0.115, None),  # 5
    (-1.4729, 0.463, 1.544),
    (-0.39848, 0.2, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.185, None),  # 9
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
