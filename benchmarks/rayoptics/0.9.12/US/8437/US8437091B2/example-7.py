"""Wide-angle lens, 3 elements, 0.51 mm, f/4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.025  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-9.45206, -0.70223, 0.77159, 0.113029, -0.381998),
    2: (-1.28545, 8.08617, -31.4909, -440.284, 4007.65),
    3: (-1.2588, 5.17142, -46.8939, 654.191, -3460.8),
    4: (21.8526, 0.309484, 272.861, -18335.2, 330927.0),
    6: (0.0299134, -0.614536, -15.5264, 192.275, -660.085),
    7: (-4.67339, -4.76195, 39.6035, -199.969, 385.623),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.90291, 0.3, 1.592),  # 1
    (0.17641, 0.252, None),
    (0.3601, 0.353, 1.634),
    (2.36968, 0.036, None),
    (0.0, 0.15, None),  # 5
    (1.34341, 0.48, 1.514),
    (-0.43001, 0.2, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.227, None),  # 9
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
