"""Camera lens, 7 elements, 1.389 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.07  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.0, -0.0003619, 6.185e-06, 0.0, 0.0, 0.0, 0.0),
    4: (-0.1727, 0.00078137, -6.159e-05, 0.0, 0.0, 0.0, 0.0),
    16: (-21.367, 0.0145, -0.005774, 0.0001636, 9.822e-05, -2.772e-05, -1.204e-06),
    17: (0.0, -0.005396, -0.00185, -0.000386, 1.373e-05, 1.911e-05, -2.231e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (12.572, 0.921, 1.79),  # 1
    (5.216, 3.351, None),
    (74.944, 0.9, 1.72),
    (3.087, 2.109, None),
    (0.0, 3.23, 1.82),  # 5
    (0.0, 3.23, 1.82),
    (0.0, 0.3, None),
    (33.066, 1.643, 1.5),
    (-5.641, 4.029, None),
    (0.0, 0.586, None),  # 10
    (5.85, 5.235, 1.82),
    (-5.119, 0.274, None),
    (-5.119, 0.547, 1.85),
    (2.899, 1.847, 1.81),
    (-13.156, 0.162, None),  # 15
    (4.709, 0.719, 1.86),
    (6.195, 0.236, None),
    (0.0, 0.6, 1.52),
    (0.0, 0.436, None),  # 19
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
