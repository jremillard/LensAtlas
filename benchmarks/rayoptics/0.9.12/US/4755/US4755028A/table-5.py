"""Projection television lens with four lenses, f/1.0, f = 78.381 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.0, -2.458e-06, 1.186e-10, 4.64e-13, -2.345e-16, 1.32e-19, -3.477e-23),
    2: (0.0, -1.856e-06, 5.516e-10, -8.511e-15, 1.615e-16, -5.779e-20, 3.687e-24),
    5: (0.0, 1.478e-06, 8.869e-10, 3.815e-13, 9.523e-17, -5.373e-20, 5.055e-23),
    6: (-1.0, 1.954e-06, 1.817e-09, -1.999e-13, 3.49e-16, 9.004e-20, 1.181e-22),
    7: (0.01, -6.038e-06, 9.754e-09, -9.658e-12, 6.578e-15, -3.86e-18, 1.441e-21),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2976.16, 8.0, 1.492),  # 1
    (-286.606, 31.893, None),
    (65.041, 21.0, 1.526),
    (-272.887, 6.862, None),
    (469.386, 9.0, 1.492),  # 5
    (-196.786, 44.813, None),
    (-34.497, 3.5, 1.586),
    (-40.2, 10.0, 1.412),
    (0.0, -4.59929, None),  # 9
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
