"""Camera lens, 6 elements, 17.84 mm, f/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.89  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, 0.000372951, 3.24602e-06, 5.33404e-08, 2.01818e-08, -9.51799e-10, 1.9126e-11),
    10: (0.0, -0.000328215, -1.8324e-05, 0.0, 0.0, 0.0, 0.0),
    11: (19.98002, 9.7327e-05, -3.03423e-06, -1.89893e-07, 1.32511e-08, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (24.961, 0.8, 1.51633),  # 1
    (13.937, 1.92, None),
    (-25.434, 0.6, 1.64769),
    (7.318, 2.79, 1.883),
    (-27.723, 0.9, None),  # 5
    (0.0, 1.1, None),
    (15.266, 2.62, 1.883),
    (-7.705, 0.6, 1.6727),
    (11.738, 1.47, None),
    (-24.824, 1.1, 1.854),  # 10
    (-26.317, 11.597, None),
    (0.0, 1.4, 1.51633),
    (0.0, 0.699807, None),  # 13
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
