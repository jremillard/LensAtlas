"""US6038068A, example 3: lens for the prime focus of an 8.2 m telescope. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.00835, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, 9.2431e-10, -1.0334e-19, -1.6536e-19, -2.8329e-29),
    12: (0.0, -5.7514e-10, -3.3456e-14, -9.7217e-19, -1.3405e-23),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-30000.0, -14211.98754, "mirror"),  # 1
    (-325.03089, -56.0, 1.51633),
    (-318.86167, -381.51365, None),
    (-13552.38382, -16.0, 1.51633),
    (-221.89367, -68.26377, None),  # 5
    (0.0, -30.0, 1.603419),
    (900.0, -14.0, 1.603112),
    (0.0, -9.65481, None),
    (-1202.74976, -15.0, 1.62004),
    (-454.94325, -30.07215, 1.51633),  # 10
    (5719.60207, -1.0, None),
    (-297.48663, -46.46515, 1.496998),
    (1235.65592, -165.0, None),
    (0.0, -15.0, 1.51633),
    (0.0, -0.4553504, None),  # 15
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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
