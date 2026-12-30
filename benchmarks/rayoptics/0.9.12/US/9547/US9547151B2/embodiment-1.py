"""Miniature camera lens, 6 elements, 6.7 mm, f/1.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.34  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.142, 0.000622, -0.00143, 0.000567, -0.000134, 0.0, 0.0),
    2: (-74.3, 0.00103, 0.00265, -0.0023, 0.000542, -5.78e-05, 0.0),
    3: (9.54, -0.0156, 0.0111, -0.00487, 0.000957, -7.64e-05, 0.0),
    4: (0.0, -0.0223, 0.0114, -0.00291, 0.000328, 0.0, 0.0),
    5: (85.7, -0.0253, 0.0051, -0.00144, 0.000435, 0.0, 0.0),
    6: (1.67, -0.0266, 0.00727, -0.00146, 0.000248, 0.0, 0.0),
    10: (-1.28, -0.0109, 0.00324, -0.000687, 8.36e-05, -3.85e-06, 0.0),
    11: (-5.91, -0.0228, 0.00159, 1.88e-05, -3.93e-06, 3.77e-09, 3.89e-09),
    12: (-1.95, -0.0235, 0.00272, -0.000205, 8.27e-06, -1.34e-07, 1.2e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.162, 1.323, 1.544),  # 1
    (-13.554, 0.112, None),
    (7.434, 0.5, 1.643),
    (3.012, 0.796, None),
    (-15.922, 0.8, 1.544),  # 5
    (-4.373, 0.05, None),
    (-3.819, 0.6, 1.636),
    (-4.936, 0.05, None),
    (-5.643, 1.025, 1.544),
    (-6.332, 0.491, None),  # 10
    (3.286, 1.415, 1.544),
    (2.315, 0.85, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.578, None),  # 14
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
