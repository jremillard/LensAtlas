"""Miniature camera lens, 6 elements, 3.22 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.16  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-12.1103, -0.0633181, -0.0779705, 0.181985, -0.302099, 0.185885, -0.0253315),
    2: (-9.04234, -0.0871325, -0.0919801, 0.191144, -0.117503, -0.0808675, 0.00999018),
    4: (-17.9544, 0.068566, -0.299086, 0.480566, -0.77976, 0.827201, -0.3883),
    5: (-3.7233, -0.0529481, -0.0770329, -0.126853, 0.0938084, -8.36767e-08, 0.0),
    6: (-2.74597, 0.00806553, 0.0336974, -0.0852789, 0.0839224, -8.50732e-08, 0.0),
    7: (-6.97332, -0.0216351, 0.00119401, 0.121889, -0.259456, 0.371524, -0.146766),
    8: (-1.0, -0.231628, -0.202638, 0.376184, -0.37112, 0.169579, -7.71625e-05),
    9: (-1.0, -0.222188, -0.0615335, 0.139469, -0.0640355, 0.0405419, -0.0204804),
    10: (10.3801, 0.080262, 0.0545109, -0.214931, 0.297662, -0.176555, 0.0386199),
    11: (-5.19697, -0.097886, 0.165875, -0.128327, 0.0650203, -0.017009, 0.00118927),
    12: (-1.0, -0.17338, -0.0197329, 0.0426406, -0.00826664, -0.00239561, 0.000651329),
    13: (-3.32043, -0.122729, 0.0435851, -0.0124999, 0.00268101, -0.000426678, 2.36162e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (12.4465, 0.666, 1.544),  # 1
    (-2.13963, -0.059, None),
    (0.0, 0.139, None),
    (2.51124, 0.274, 1.65),
    (1.4055, 0.127, None),  # 5
    (1.74118, 0.337, 1.544),
    (2.4796, 0.523, None),
    (9.632, 0.253, 1.65),
    (4.892, 0.135, None),
    (-4.1295, 0.552, 1.544),  # 10
    (-1.26285, 0.157, None),
    (2.12769, 0.582, 1.53),
    (0.96539, 0.5, None),
    (0.0, 0.2, 1.517),
    (0.0, 0.292, None),  # 15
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
