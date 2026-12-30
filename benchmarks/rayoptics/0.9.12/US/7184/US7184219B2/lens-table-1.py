"""Projection lens, 14 elements, 10.1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.51  # no value depends on it
DISTANCE = 1100.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.3644e-05, -1.0494e-08, 7.2586e-12, -2.0652e-15),
    2: (0.0, 1.0026e-05, -2.3509e-09, -1.2569e-11, 6.7618e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (281.953, 5.5, 1.525),  # 1
    (51.339, 9.3, None),
    (45.011, 2.6, 1.67),
    (16.6, 12.5, None),
    (-63.658, 2.1, 1.743),  # 5
    (22.831, 15.2, None),
    (41.789, 11.2, 1.673),
    (-22.798, 2.0, 1.847),
    (-41.292, 13.0, None),
    (64.543, 1.8, 1.773),  # 10
    (12.224, 7.5, 1.62),
    (-138.546, 3.0, None),
    (-24.632, 1.7, 1.847),
    (-72.509, 0.4, None),
    (20.672, 5.8, 1.62),  # 15
    (-20.672, 1.8, 1.834),
    (24.825, 4.9, 1.516),
    (-24.825, 0.3, None),
    (62.085, 1.7, 1.834),
    (15.18, 4.6, 1.487),  # 20
    (-57.341, 0.3, None),
    (52.393, 3.0, 1.487),
    (-52.393, 35.66, None),  # 23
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
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
