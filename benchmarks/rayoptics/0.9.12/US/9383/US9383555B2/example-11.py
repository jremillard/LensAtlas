"""Camera lens, 6 elements, 4.63 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    6: (-1.0, 0.0069491169, -0.0011665683, 0.00038658669, -0.00085694348, -0.00016694382, 3.6667459e-05, 1.5605668e-05, 8.6704854e-06),
    7: (-1.0, 0.0037977043, -0.00141381, -0.0029945546, 0.00066171399, 0.00022575915, -0.00024805027, 7.7273291e-05, -1.4400348e-05),
    8: (-4.1504, -7.589321e-05, -0.0063761889, 0.0004183797, -0.00025203552, -7.4024389e-05, 2.2513143e-05, 3.6260881e-06, -1.6287053e-05),
    10: (-1.0, 0.0014783705, 0.0041839284, 0.00028847223, -0.00016528467, -4.7066044e-05, 7.3698993e-05, 0.0, 0.0),
    11: (-1.0, -0.0041870275, 0.0087774782, 0.0011809445, -0.0021519802, -0.00089626218, 0.00037362965, 0.0, 0.0),
    12: (-1.0, -0.01709039, 0.015572234, -0.0055835232, -0.0016456988, -0.00022668273, 0.00013207277, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-16.3017, 1.00005, 1.5891),  # 1
    (3.262, 1.66835, None),
    (9.6106, 3.00019, 1.883),
    (-5.502, 2e-05, None),
    (0.0, 0.70002, None),  # 5
    (-4.6259, 0.7, 1.6336),
    (7.0221, 0.15, None),
    (3.8083, 2.30004, 1.5339),
    (-3.8264, 0.2, None),
    (-50.0, 1.80007, 1.5339),  # 10
    (-11.0661, 0.6, None),
    (-10.8159, 0.7, 1.6336),
    (0.0, 3.1, None),
    (0.0, 0.8, 1.5168),
    (0.0, 0.38183, None),  # 15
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
