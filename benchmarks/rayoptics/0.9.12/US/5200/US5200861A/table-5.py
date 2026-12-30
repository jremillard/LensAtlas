"""Wide-angle projection lens with even light, 48.2 mm, F/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 3
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -3.4319e-07, -1.7626e-09, -4.6642e-10, 4.5028e-12, -1.6393e-14, 1.8773e-17),
    2: (0.0, -7.6937e-06, -2.8057e-08, -9.13e-10, 9.5135e-12, -1.5166e-14, -3.1014e-16),
    4: (0.0, -7.4018e-06, -9.7035e-08, 6.3968e-10, -1.1683e-11, -6.8868e-15, 2.2915e-16),
    5: (0.0, -3.9284e-06, -3.0285e-08, 4.7568e-10, -4.4044e-12, 1.5896e-14, -2.4403e-17),
    8: (0.0, -1.7259e-06, -7.847e-10, 1.0852e-13, 1.0731e-16, 1.2067e-20, -5.7939e-23),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (17.3785, 9.5508, 1.49378),  # 1
    (12.9715, 7.8392, None),
    (0.0, 12.936, None),
    (-14.7852, 9.5508, 1.49378),
    (-19.1575, 2.0, None),  # 5
    (161.644, 21.0, 1.811),
    (-70.857, 14.6467, None),
    (226.3368, 12.0, 1.49378),
    (-70.4748, 30.542, None),
    (0.0, 7.5, 1.52458),  # 10
    (0.0, 0.0001, None),  # 11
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
