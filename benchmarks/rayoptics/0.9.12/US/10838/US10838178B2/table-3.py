"""Wide-angle lens, 6 elements, 1.042 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.052  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.026009, -0.0040152, 0.00018167, 7.9163e-06),
    4: (0.0, -0.019073, 0.021068, -0.02074, 0.00164),
    5: (0.0, -0.051692, -0.0043777, 0.011309, -0.0030211),
    6: (0.0, -0.021355, 0.020593, -0.008971, 0.0015518),
    8: (0.0, -0.010676, -0.00099704, 0.0035557, -0.0045571),
    9: (0.0, 0.04371, -0.0036855, 0.0005495, 0.00013683),
    10: (0.0, -0.017896, 0.020908, -0.027144, 0.010597),
    11: (0.0, -0.019367, -0.0023874, 0.00066277, -0.00032447),
    12: (0.0, -0.0065217, 0.0014105, 8.7606e-05, 0.00016648),
    13: (0.0, 0.048694, 0.013798, -0.0032418, 0.001197),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (13.882, 1.3, 1.65844),  # 1
    (3.5, 1.256, None),
    (62.479, 0.8, 1.544),
    (1.548, 1.28, None),
    (-3.96, 1.5, 1.64),  # 5
    (-2.625, 0.673, None),
    (0.0, 0.652, None),
    (2.332, 1.25, 1.544),
    (-1.591, 0.147, None),
    (-1.865, 0.7, 1.64),  # 10
    (2.748, 0.115, None),
    (2.693, 1.25, 1.544),
    (-1.95, 0.81, None),
    (0.0, 1.0, 1.5168),
    (0.0, 0.3, None),  # 15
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
