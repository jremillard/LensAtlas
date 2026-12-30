"""Wide-angle lens for a small camera, 2 plastic lenses, 4.04 mm, f/2.56. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.001061004, 5.417751e-08, 4.249627e-10, 7.096641e-13),
    2: (0.0, 0.00180197, -1.42548e-06, 2.89284e-10, 6.897065e-13),
    3: (0.0, -0.001826891, -1.74545e-07, -5.367463e-10, -8.809032e-13),
    4: (0.0, 0.007137394, -3.267971e-07, -5.511439e-10, -8.902545e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (13.845, 2.3, 1.52832),  # 1
    (2.23, 3.3, None),
    (3.59, 3.8, 1.49217),
    (-3.348, 1.0, None),
    (0.0, 1.8, 1.51825),  # 5
    (0.0, 3.846576, None),  # 6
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
out["bf_air"] = None  # this program cannot calculate it
out["f1_over_f"] = None  # this program cannot calculate it
print(json.dumps(out))
