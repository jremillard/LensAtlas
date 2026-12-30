"""Camera lens, 4 elements, 100 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10
    4: (0.084519, 6.63372e-07, -3.7400000000000004e-08, 3.3100100000000002e-09, -5.77508e-11, 7.5938e-13, -6.16511e-14, -2.84727e-16),
    8: (-0.91385, -1.2589800000000001e-05, 1.8780499999999998e-07, -4.5985199999999995e-08, -2.99232e-10, 1.2010099999999999e-10, 4.5732e-14, -3.19917e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (27.015, 9.47, 1.6968),  # 1
    (56.991, 3.53, None),
    (-121.48, 2.35, 1.567),
    (27.786, 3.59, None),
    (37.352, 7.35, 1.492),  # 5
    (-57.592, 21.61, None),
    (-16.695, 5.44, 1.567),
    (-20.454, 51.022448, None),  # 8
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
