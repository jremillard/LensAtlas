"""Projection lens, 10 elements, 60.509 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (-40.5946, -4.74285e-07, 1.89496e-10, 2.09117e-13, 1.00847e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (112.754, 3.0, 1.59143),  # 1
    (60.466, 10.0, None),
    (114.559, 10.5, 1.62408),
    (-269.553, 0.2, None),
    (111.591, 3.0, 1.66152),  # 5
    (35.325, 28.54, None),
    (4306.29, 13.4, 1.62408),
    (-27.17, 12.45, 1.6966),
    (173.195, 62.87, None),
    (-194.62, 2.0, 1.79192),  # 10
    (183.071, 8.5, 1.51825),
    (-83.796, 0.3, None),
    (-509.902, 6.7, 1.51825),
    (-97.465, 0.2, None),
    (252.748, 8.5, 1.51825),  # 15
    (-113.928, 169.15, None),
    (0.0, 8.0, 1.49383),
    (-87.188, 8.445849, None),  # 18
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
