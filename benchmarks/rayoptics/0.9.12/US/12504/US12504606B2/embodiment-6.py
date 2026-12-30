"""Camera lens, 4 elements, 30.9 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.27965, 0.0002185238, 7.624195e-06, 5.354501e-07, -2.68195e-08, 3.694927e-09, -3.441012e-10),
    2: (0.0, 0.0005943938, 3.776041e-06, -1.241556e-06, -1.074285e-08, -1.855852e-09, 0.0),
    4: (0.0, -0.000100475, -3.231913e-07, -2.08694e-07, 4.535841e-07, 0.0, 0.0),
    5: (0.0679, -0.0004206158, 1.025803e-05, -1.189531e-05, 7.857699e-07, -2.191706e-08, 0.0),
    7: (-5.33868, -0.0006757157, -7.634305e-06, 1.267722e-05, -4.230004e-07, -6.054531e-08, 5.249441e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (6.375, 2.3, 1.5348),  # 1
    (-18.357, 0.05, None),
    (-27.485, 1.33, 1.61444),
    (5.896, 1.417, None),
    (6.625, 2.5, 1.65037),  # 5
    (-8.082, 0.05, None),
    (-10.356, 0.7, 1.63492),
    (5.965, 18.0, None),
    (0.0, 0.11, 1.5168),
    (0.0, 0.737, None),  # 10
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
