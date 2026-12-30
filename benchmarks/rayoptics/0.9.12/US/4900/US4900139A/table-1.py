"""Projection television lens with a thin correction lens, 6 lenses, f = 169.6 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -2.31e-07, -3.115e-11, 1.117e-15, -4.454e-19, 7.641e-23, -3.878e-27),
    2: (0.0, -1.901e-07, -2.372e-11, 1.94e-15, -3.978e-19, 6.081e-23, -3.494e-27),
    9: (0.0, -2.135e-08, -3.129e-11, -1.604e-14, 2.514e-19, 2.123e-21, -2.994e-25),
    10: (0.0, 1.728e-07, -6.89e-11, 1.558e-15, 1.647e-18, 1.056e-21, -1.015e-25),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (283.871, 21.7, 1.491),  # 1
    (-1056.263, 49.8, None),
    (-329.768, 7.4, 1.673),
    (137.72, 0.74, None),
    (142.596, 30.0, 1.589),  # 5
    (-277.752, 0.25, None),
    (133.119, 32.4, 1.517),
    (-253.947, 62.1, None),
    (-1569.033, 10.0, 1.491),
    (3665.023, 36.42, None),  # 10
    (-69.434, 8.0, 1.517),
    (-70.013, 18.0, 1.41),
    (0.0, -4.337437, None),  # 13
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
