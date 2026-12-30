"""Projection television lens, 100 mm F/1.05, embodiment 9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1513.968  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, -1.1002e-07, 1.1505e-10, -1.0133e-13, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, 5.8585e-07, 1.3774e-10, -8.0329e-14, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 4.871e-07, 3.0672e-09, -2.5403e-12, 7.8804e-16, 8.6092e-20, 2.9169e-23, 4.1738e-27),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (77.36, 14.87, 1.491),  # 1
    (155.39, 14.84, None),
    (111.03, 11.03, 1.62),
    (-1133.31, 10.65, None),
    (751.65, 3.45, 1.683),  # 5
    (63.75, 11.78, None),
    (82.62, 21.73, 1.62),
    (-97.05, 48.91, None),
    (-40.39, 3.45, 1.491),
    (0.0, 5.34, None),  # 10
    (0.0, 10.34, 1.536),
    (0.0, 0.0, None),  # 12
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
out["image"] = focus(lens)
print(json.dumps(out))
