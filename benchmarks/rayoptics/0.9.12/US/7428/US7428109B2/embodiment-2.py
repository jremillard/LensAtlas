"""Miniature camera lens, 2 elements, 1.91 mm, f/3.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.096  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-19.997305, -0.29352, 0.064064, -17.73, 10.827),
    3: (-2.967407, -1.2639, 1.4651, -1.9914, -1.0016),
    4: (-1.598736, -0.44386, 1.5067, -4.86, 7.483),
    5: (-1.260639, 0.43073, 0.18975, -0.4953, 0.33053),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.13, None),  # 1
    (2.2594, 0.98, 1.53),
    (-0.5232, 0.34, None),
    (-0.3053, 0.53, 1.59),
    (-0.7156, 0.56, None),  # 5
    (0.0, 0.21, 1.52),
    (0.0, 0.1, None),
    (0.0, 0.010556, None),  # 8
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
