"""Wide-angle lens, 5 elements, 5.05 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.59, -0.002582, -0.0001899, -2.499e-06, 1.096e-06, -4.849e-08, 6.916e-10),
    2: (-0.72, -0.008786, -0.001544, 0.0001963, -1.012e-05, 2.931e-08, -4.138e-12),
    10: (0.0, -0.00288, -9.555e-05, 1.485e-05, -4.222e-06, 1.604e-16, 3.511e-19),
    11: (0.0, -0.00395, 0.0003398, -4.031e-05, 8.717e-07, 4.31e-16, -5.39e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.359, 2.423, 1.814),  # 1
    (1.879, 3.244, None),
    (12.43, 4.736, 1.702),
    (-6.954, 0.7, None),
    (0.0, 0.1, None),  # 5
    (4.451, 3.15, 1.5),
    (-6.803, 0.25, None),
    (-5.983, 0.5, 1.823),
    (14.646, 0.566, None),
    (7.164, 2.062, 1.696),  # 10
    (0.0, 2.241, None),  # 11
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
