"""Miniature camera lens, 4 elements, 4.5 mm, f/3.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.18093, 0.0045318, 0.0041201, 0.0),
    2: (3.9847, 0.00095441, -0.028751, 0.0),
    4: (-0.44472, -0.071775, 0.07104, -0.16964),
    5: (-0.74056, 0.010694, 0.041614, 0.0),
    6: (22.912, 0.013407, -0.0014085, 0.0),
    7: (3.1891, -0.017929, 0.0023492, 0.0),
    8: (-3.5486e+19, 0.0015087, -0.00014407, 0.0),
    9: (-593180000.0, -0.0010964, -0.00066442, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.63, 0.97, 1.6779),  # 1
    (2.86, 0.2, None),
    (0.0, 0.52, None),
    (-1.05, 0.5, 1.5839),
    (-1.26, 0.1, None),  # 5
    (-19.08, 1.09, 1.5091),
    (-6.5, 0.1, None),
    (300.0, 1.91, 1.5091),
    (-20.64, 0.79, None),  # 9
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
