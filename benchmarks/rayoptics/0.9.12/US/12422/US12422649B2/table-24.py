"""Camera lens, 5 elements, 16.632 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.83  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.1226, -0.00093075, -1.1729e-05, 3.4568e-07, -1.0454e-08, 1.9249e-10),
    2: (-0.025, -0.0014403, -1.9229e-05, 8.6547e-07, -3.5577e-08, 6.1229e-10),
    9: (1.1787, -0.00098037, 3.1404e-07, -1.8226e-06, 2.1966e-07, -6.3914e-09),
    10: (-1.5195, -0.00054474, 4.1466e-06, 7.5017e-08, 1.3295e-08, -3.7659e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (8.395, 1.8958, 1.59),  # 1
    (6.3181, 1.9445, None),
    (0.0, 4.7599, None),
    (22.6107, 3.1507, 1.62),
    (-14.8456, 0.1, None),  # 5
    (7.6717, 3.3101, 1.64),
    (-50.2952, 1.8692, 1.76),
    (6.6928, 1.7942, None),
    (-14.9853, 5.0042, 1.69),
    (-19.8862, 1.0, None),  # 10
    (0.0, 0.55, 1.52),
    (0.0, 3.1103, None),
    (0.0, 0.5, 1.52),
    (0.0, 0.125, None),  # 14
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
