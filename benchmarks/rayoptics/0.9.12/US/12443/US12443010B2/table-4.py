"""Wide-angle lens, 7 elements, 1.493 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.076  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -0.0055352, 0.00062754, 0.00017277, -6.0125e-06, -2.8063e-06),
    6: (-31.188548, -0.001468, -0.0019551, 0.0017968, -0.00042798, 8.712e-05),
    10: (0.0, -0.0051674, -0.003006, 0.0045413, -0.0019708, 0.0001554),
    11: (0.0, -0.067613, 0.020916, -0.011965, 0.0046629, -0.00043022),
    12: (0.0, -0.030587, 0.01084, -0.0027738, 0.00050917, -8.1275e-05),
    13: (-7.161578, -0.0045768, 0.00083462, -0.00038943, 7.8644e-05, -8.9361e-06),
    14: (0.0, 0.0017889, -9.1603e-05, -3.9052e-05, 1.7705e-06, 4.2037e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (9.0, 1.0, 1.8),  # 1
    (3.5, 2.25, None),
    (11.7, 0.6, 1.77),
    (2.3, 1.57, None),
    (-5.3, 0.84, 1.54),  # 5
    (9.5, 0.4, None),
    (4.0, 2.1, 1.92),
    (54.7, 0.1, None),
    (0.0, 0.15, None),
    (3.5, 2.1, 1.54),  # 10
    (-1.8, 0.58, 1.64),
    (10.6, 0.5, None),
    (3.3, 2.4, 1.59),
    (-4.5, 0.1, None),
    (0.0, 0.55, 1.52),  # 15
    (0.0, 0.5, None),
    (0.0, 0.4, 1.52),
    (0.0, 1.8, None),  # 18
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
