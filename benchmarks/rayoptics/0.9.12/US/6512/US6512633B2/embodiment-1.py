"""Camera lens, 12 elements, 235 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    19: (0.0, 9.8497e-07, -3.4633e-10),
    20: (0.0, -3.5028e-08, -2.5074e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (109.165, 12.746, 1.4952),  # 1
    (-235.801, 0.335, None),
    (97.249, 11.551, 1.4952),
    (-630.979, 3.0, None),
    (-258.395, 2.947, 1.6942),  # 5
    (129.673, 62.136, None),
    (-594.849, 1.992, 1.65446),
    (3603.604, 1.075, None),
    (79.232, 3.186, 1.60331),
    (154.874, 2.39, None),  # 10
    (-910.026, 5.178, 1.71736),
    (-60.834, 1.474, 1.60311),
    (142.908, 3.0, None),
    (-186.598, 1.354, 1.67),
    (73.964, 16.33, None),  # 15
    (0.0, 3.0, None),
    (55.444, 6.0, 1.5817),
    (-71.284, 1.2, 1.80741),
    (-130.133, 1.144, None),
    (70.937, 4.0, 1.7725),  # 20
    (41.243, 5.0, None),
    (-59.589, 2.0, 1.7106),
    (-46.43, 7.391, None),
    (0.0, 1.434, 1.5168),
    (0.0, 65.453722, None),  # 25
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
