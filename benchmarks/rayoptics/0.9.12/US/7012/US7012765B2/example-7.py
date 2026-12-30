"""Camera lens, 4 elements, 5.5 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.24767, 0.0048349, 0.0033192, -0.0012695, 0.0, 0.0),
    2: (96.745, -0.0085463, -0.0046499, -0.0077898, 0.0, 0.0),
    4: (2.4215, 0.0079705, -0.011964, 0.021808, 0.0, 0.0),
    5: (18.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (15.813, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-3.1703, -0.038056, 0.0076087, -0.0011375, 0.00022891, -1.2656e-05),
    8: (-4.8111, -0.029258, 0.0059602, -0.00056381, 2.7513e-05, -5.1591e-07),
    9: (-5.2861, -0.021571, 0.0023485, -0.00018673, 1.0756e-05, -2.2792e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.477, 1.1, 1.5318),  # 1
    (11.243, 0.19, None),
    (0.0, 0.74, None),
    (-2.18, 0.68, 1.583),
    (-7.412, 0.2, None),  # 5
    (-9.67, 1.54, 1.5318),
    (-1.437, 0.1, None),
    (4.144, 0.88, 1.5318),
    (1.52, 0.8, None),
    (0.0, 0.3, 1.51633),  # 10
    (0.0, 0.2, None),
    (0.0, 0.3, 1.51633),
    (0.0, 1.071863, None),  # 13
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
