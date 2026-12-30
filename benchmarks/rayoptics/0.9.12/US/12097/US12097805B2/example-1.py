"""Camera lens, 7 elements, 8 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.4  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.7428199, -0.000519, 1.66e-06, -2.49e-08, 5.58e-11, 1.22e-12, -6.48e-15),
    2: (0.01008412, -0.00211, 7.9e-05, -1.9e-06, 2.9e-08, -2.17e-10, 0.0),
    3: (0.0, 0.000375, 3.57e-06, -4.36e-08, -1.43e-09, -3.2e-11, 0.0),
    4: (0.0, 0.000922, -0.000111, 9.53e-08, 1.25e-07, 2.22e-10, 0.0),
    14: (-25.146264, 0.00114, -3.51e-05, -1.16e-05, 9.47e-07, 0.0, 0.0),
    15: (0.0, -0.00544, 0.000792, -6.03e-05, 2.05e-06, -2.46e-08, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (6.44, 3.74, 1.661),  # 1
    (7.77, 1.27, None),
    (11.42, 2.94, 1.861),
    (5.11, 1.29, None),
    (10.17, 2.89, 1.841),  # 5
    (3.93, 2.89, None),
    (6.69, 1.05, 1.535),
    (-6.62, 0.62, None),
    (0.0, 1.23, None),
    (5.8, 1.14, 1.631),  # 10
    (-5.73, 0.1, None),
    (-4.74, 0.25, 1.859),
    (9.79, 0.11, None),
    (7.71, 1.58, 1.657),
    (-6.3, 1.21, None),  # 15
    (0.0, 0.65, 1.56),
    (0.0, 1.64, None),
    (0.0, 0.3, 1.5),
    (0.0, 0.1, None),  # 19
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
