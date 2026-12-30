"""Projection lens, 17 elements, -12.4 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22  # not given in the patent
EPD = 0.62  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-5.609, 3.441e-05, -3.798e-07, 9.898e-10, -6.188e-12, 1.01e-14),
    2: (-0.4544, 8.402e-05, -1.196e-07, -1.241e-08, 4.265e-10, -9.531e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (23.948, 4.85, 1.693),  # 1
    (7.01, 3.3, None),
    (13.156, 2.21, 1.805),
    (24.194, 1.38, None),
    (-227.645, 6.0, 1.688),  # 5
    (10.261, 4.33, 1.788),
    (-18.411, 9.56, None),
    (-11.847, 1.48, 1.805),
    (708.273, 1.9, None),
    (-22.312, 3.73, 1.772),  # 10
    (-12.013, 0.5, None),
    (-81.905, 3.83, 1.772),
    (-22.103, 0.5, None),
    (55.88, 3.97, 1.696),
    (-69.76, 35.78, None),  # 15
    (-13.289, 7.0, 1.772),
    (-19.179, 1.23, None),
    (-67.392, 5.14, 1.696),
    (-29.305, 0.5, None),
    (26.402, 6.13, 1.834),  # 20
    (78.428, 28.29, None),
    (-12.813, 4.78, 1.805),
    (107.016, 0.85, None),
    (-53.535, 3.24, 1.805),
    (29.655, 7.8, 1.487),  # 25
    (-9.547, 1.1, 1.755),
    (-17.122, 0.5, None),
    (-80.069, 4.88, 1.595),
    (-17.861, 2.49, None),
    (46.209, 3.72, 1.808),  # 30
    (-148.016, 1.5, None),
    (0.0, 31.74, 1.516),
    (0.0, 7.5, 1.516),
    (0.0, 19.5, 1.805),
    (0.0, 7.581435, None),  # 35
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
