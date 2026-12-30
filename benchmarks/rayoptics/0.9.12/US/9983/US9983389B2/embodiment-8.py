"""Camera lens, 7 elements, 1.9 mm, f/2.57. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.095  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -0.00016521, 3.295791e-06, -5.704228e-07, 1.523762e-08),
    4: (-1.0, 0.002143847, 8.511204e-05, 3.36009e-06, -2.523962e-07),
    7: (0.0, 0.000426925, 4.238474e-05, 0.0, 0.0),
    8: (0.0, 0.0008867001, 6.505277e-05, 0.0, 0.0),
    13: (0.0, -0.002658305, 6.127894e-05, -4.127637e-06, -2.994694e-07),
    14: (0.0, 0.001489622, -3.994775e-05, 2.102051e-07, -3.535486e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (14.951, 1.0, 1.835),  # 1
    (5.923, 2.17, None),
    (9.828, 0.8, 1.74),
    (3.0, 4.11, None),
    (-4.396, 2.48, 1.687),  # 5
    (-9.01, 0.1, None),
    (6.05, 1.32, 1.813),
    (42.854, 0.5, None),
    (0.0, 2.39, None),
    (5.332, 2.05, 1.593),  # 10
    (-3.947, 0.4, 1.847),
    (10.859, 0.42, None),
    (5.677, 2.56, 1.69),
    (-6.858, 3.07, None),
    (0.0, 0.3, 1.517),  # 15
    (0.0, 0.3, None),
    (0.0, 0.5, 1.517),
    (0.0, 0.54, None),  # 18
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
