"""Wide angle projection television lens, 59.9 mm F/1.16, table VII. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -6.256e-07, 5.85e-10, -7.773e-14, -1.671e-17, -2.267e-21, 2.325e-24),
    2: (0.01, -1.008e-07, 3.756e-10, 7.565e-13, -2.12e-17, -2.762e-19, 1.459e-22),
    3: (-0.1, -2.997e-06, -1.534e-09, 9.141e-13, 9.078e-16, 3.723e-19, -6.479e-22),
    4: (-0.1, -1.214e-06, -2.125e-10, 1.425e-13, 9.688e-16, 2.489e-19, -4.171e-22),
    5: (0.0, 3.188e-08, -8.748e-12, 1.001e-15, 8.191e-18, 2.566e-21, -2.504e-24),
    7: (0.01, 1.588e-06, 1.207e-09, 6.269e-14, 1.102e-16, 3.738e-19, -1.257e-22),
    8: (0.0, 1.361e-06, 3.639e-10, 6.304e-13, 2.434e-16, 5.628e-20, -2.897e-22),
    9: (-1.0, -9.237e-06, 7.308e-09, -2.337e-11, 1.918e-14, 1.947e-18, -9.905e-21),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (127.389, 6.243, 1.491),  # 1
    (56.948, 34.042, None),
    (224.18, 7.0, 1.491),
    (-106.944, 17.452, None),
    (429.048, 21.5, 1.491),  # 5
    (-59.651, 0.217, None),
    (103.738, 10.992, 1.491),
    (-798.572, 39.23, None),
    (-49.054, 2.0, 1.491),
    (0.0, 9.494043, None),  # 10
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
