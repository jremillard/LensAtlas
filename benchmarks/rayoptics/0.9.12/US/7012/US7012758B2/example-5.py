"""Wide-angle projection lens for a mirror chip, 10.44 mm, F/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.52  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 1.24443e-06, -1.1822e-09, -3.67403e-12, 4.80843e-15),
    6: (-0.87734, -5.43743e-06, -8.54385e-09, -1.04337e-11, 8.11728e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (68.8151, 3.2, 1.6031),  # 1
    (35.923, 11.6172, None),
    (62.2452, 2.5, 1.713),
    (28.6619, 7.4286, None),
    (35.7256, 3.0, 1.5305),  # 5
    (16.4987, 20.0, None),
    (0.0, 67.0, 1.5168),
    (0.0, 5.0, None),
    (152.223, 3.5685, 1.7859),
    (-148.434, 5.0892, None),  # 10
    (43.4957, 2.714, 1.834),
    (87.8835, 24.1614, None),
    (0.0, 5.1249, None),
    (-50.7238, 1.0, 1.8061),
    (23.5256, 3.5205, 1.4875),  # 15
    (-34.5179, 14.5594, None),
    (114.84, 1.2, 1.8061),
    (41.7463, 7.3874, 1.4875),
    (-35.8314, 0.2, None),
    (32.1309, 6.7326, 1.497),  # 20
    (-112.874, 4.8359, None),
    (0.0, 24.0, 1.5168),
    (0.0, 3.5, None),
    (0.0, 3.0, 1.5085),
    (0.0, 0.5, None),  # 25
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
