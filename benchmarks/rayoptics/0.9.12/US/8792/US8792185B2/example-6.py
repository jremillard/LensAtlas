"""Wide-angle lens, 5 elements, 2.68 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    6: (4.743, -0.14113, 0.061791, -0.042068, 0.032032, -0.022255, 0.0046356),
    7: (-3.832, -0.10287, 0.060235, -0.026115, 0.0069199, -0.0013203, 0.0),
    8: (1.7848, -0.053489, -0.00059874, 0.0065279, -0.0015507, 1.5094e-23, 0.0),
    9: (-0.66885, -0.027318, 0.014683, -0.013535, 0.0090042, -0.0034429, 0.00062137),
    10: (-13.762, -0.090846, 0.0059611, 0.004126, -0.0015998, 0.00019995, 0.0),
    11: (-6.1581, -0.077777, 0.018638, -0.0029214, 0.00024467, -5.3591e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (199.564, 0.8, 1.729),  # 1
    (2.498, 2.49, None),
    (5.455, 3.314, 1.804),
    (-5.455, 0.061, None),
    (0.0, 0.564, None),  # 5
    (5.975, 0.35, 1.64),
    (1.724, 0.096, None),
    (2.981, 1.513, 1.535),
    (-2.413, 1.112, None),
    (2.785, 0.4, 1.64),  # 10
    (1.846, 1.5, None),
    (0.0, 0.3, 1.516),
    (0.0, 0.501, None),  # 13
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
