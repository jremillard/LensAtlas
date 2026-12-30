"""Wide angle projection television lens, 58.6 mm F/1.16, table IV. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.026e-07, -9.636e-11, 5.512e-15, 1.553e-17, 2.891e-21, -2.098e-24),
    2: (0.01, 3.737e-07, -1.449e-10, 3.349e-13, -8.879e-17, -2.552e-20, 8.072e-23),
    3: (-1.0, 2.045e-07, -1.423e-10, 9.892e-14, -6.524e-17, -3.702e-21, -8.153e-24),
    4: (0.02, 7.369e-07, 5.642e-11, 9.767e-15, -8.64e-17, 2.879e-21, 2.691e-24),
    5: (0.01, -4.905e-07, 7.089e-11, 1.758e-14, 2.095e-17, 5.11e-22, -4.245e-24),
    6: (0.0, 6.019e-07, 1.516e-10, -4.171e-14, -7.276e-18, -7.367e-23, -2.058e-24),
    7: (-1.0, -1.063e-05, -1.062e-09, -4.329e-12, 9.379e-15, -2.215e-18, -7.526e-21),
    8: (0.0, -1.784e-06, 7.768e-10, -1.799e-14, -3.822e-17, -2.425e-21, 2.987e-25),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (146.93, 6.243, 1.491),  # 1
    (56.741, 64.829, None),
    (47.617, 25.035, 1.492),
    (-624.122, 0.239, None),
    (208.956, 21.064, 1.491),  # 5
    (-70.14, 42.611, None),
    (-42.446, 2.0, 1.491),
    (779.24, 9.702958, None),  # 8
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
