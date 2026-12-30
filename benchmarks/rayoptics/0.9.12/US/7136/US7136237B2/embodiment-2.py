"""Telephoto lens, 16 elements, 392.03 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (196.1625, -9.401161e-09, 1.032022e-13, 6.250657e-17, 5.916707e-21),
    26: (-2.484499, -4.752855e-07, -1.185466e-10, 3.450231e-13, -2.73125e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (140.958, 11.87, 1.82075),  # 1
    (-623.662, 0.2, 1.57159),
    (-1545.484, 0.15, None),
    (83.759, 10.44, 1.50885),
    (290.96, 7.1, None),  # 5
    (-1470.45, 4.0, 1.84356),
    (113.299, 0.15, None),
    (67.327, 10.53, 1.487),
    (354.463, 7.58, None),
    (46.347, 5.3, 1.77373),  # 10
    (35.325, 11.12, None),
    (260.607, 1.8, 1.43384),
    (79.619, 19.88, None),
    (0.0, 25.15, None),
    (135.093, 1.3, 1.87172),  # 15
    (36.159, 5.15, 1.487),
    (-139.571, 0.3, None),
    (213.465, 4.57, 1.84915),
    (-41.466, 1.3, 1.885),
    (44.79, 9.44, None),  # 20
    (-190.156, 1.3, 1.885),
    (80.293, 1.6, None),
    (86.901, 7.91, 1.63906),
    (-27.409, 1.4, 1.885),
    (-392.954, 5.18, None),  # 25
    (67.383, 0.05, 1.57159),
    (76.988, 8.73, 1.51515),
    (-52.893, 1.0, None),
    (0.0, 2.0, 1.51633),
    (0.0, 62.48632, None),  # 30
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
