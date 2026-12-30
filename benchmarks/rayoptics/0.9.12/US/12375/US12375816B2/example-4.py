"""Camera lens, 8 elements, 1.68 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.084  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.0, 0.0001993, -1.433e-06, 8.854e-09, -3.173e-11, 5.492e-14, 0.0, 0.0),
    4: (0.0, -9.495e-06, -1.551e-05, 2.363e-07, -7.758e-10, 0.0, 0.0, 0.0),
    7: (0.0, -0.0003736, 9.804e-06, -7.118e-07, -5.323e-08, 0.0, 0.0, 0.0),
    15: (-1.777e-10, -0.002345, 8.789e-05, -8.009e-06, 2.916e-07, -4.676e-09, 3.446e-11, -9.581e-14),
    16: (-6.509, -0.002507, 0.0002378, -1.752e-05, 5.855e-07, -9.714e-09, 7.901e-11, -2.521e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (137.12, 1.0, 1.851),  # 1
    (8.22, 5.13, None),
    (14.98, 1.0, 1.583),
    (5.1, 2.55, None),
    (9.11, 0.8, 1.516),  # 5
    (3.97, 3.28, None),
    (-3.56, 0.71, 1.516),
    (-4.02, 1.93, None),
    (0.0, 0.1, None),
    (9.23, 2.1, 1.673),  # 10
    (-13.9, 3.04, None),
    (8.45, 3.03, 1.703),
    (-4.26, 0.5, 1.923),
    (9.75, 0.2, None),
    (5.85, 3.79, 1.583),  # 15
    (-5.37, 2.1, None),
    (0.0, 0.65, 1.516),
    (0.0, 1.1, None),  # 18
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
