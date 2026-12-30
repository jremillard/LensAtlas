"""Wide-angle lens, 9 elements, 1 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.06463, 0.061011, -0.0048269, 0.00080674, 1.6999e-05),
    2: (0.0, 0.065214, -0.0019858, -0.00026216, -6.3695e-07),
    11: (1.4452, -0.026432, -0.00062042, 1.9473e-05, 1.5208e-07),
    12: (-0.88742, 0.090897, 0.00061896, -3.4268e-05, -1.3635e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-6.816, 0.306, 1.50918),  # 1
    (-5.418, 0.108, None),
    (2.39, 0.184, 1.62041),
    (1.115, 0.52, None),
    (7.061, 0.153, 1.62041),  # 5
    (1.231, 1.256, None),
    (11.193, 0.134, 1.48749),
    (1.628, 0.525, 1.67003),
    (-2.414, 0.337, None),
    (0.0, 0.891, None),  # 10
    (-2.567, 0.23, 1.50918),
    (-2.445, 0.145, None),
    (-2.414, 0.142, 1.84666),
    (2.296, 0.566, 1.5168),
    (-1.761, 0.008, None),  # 15
    (7.551, 0.511, 1.7725),
    (-2.063, 0.849, None),
    (0.0, 2.105, 1.5168),
    (0.0, -0.001405491, None),  # 19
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
