"""Wide-angle lens, 14 elements, 14.35 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.72  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 7.4564e-07, 1.1836e-09, -8.4905e-13, 2.9939e-16),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (69.55, 10.0, 1.6031),  # 1
    (72.5, 0.15, None),
    (37.93, 3.1, 1.6968),
    (19.76, 11.61, None),
    (34.65, 1.7, 1.6968),  # 5
    (18.98, 5.63, None),
    (36.67, 1.3, 1.7725),
    (18.39, 5.98, None),
    (0.0, 1.8, 1.5163),
    (0.0, 0.8, None),  # 10
    (-605.88, 1.5, 1.6968),
    (14.82, 7.42, 1.6034),
    (-42.7, 0.5, None),
    (25.4, 0.9, 1.7725),
    (13.65, 1.14, None),  # 15
    (16.78, 6.0, 1.5112),
    (-2302.13, 2.5, None),
    (1037.13, 5.4, 1.5112),
    (-44.79, 0.2, None),
    (140.52, 5.4, 1.699),  # 20
    (-18.65, 2.15, 1.5955),
    (51.92, 1.0, None),
    (-168.6, 0.8, 1.9229),
    (28.89, 5.1, 1.4875),
    (-18.84, 0.15, None),  # 25
    (-528.51, 2.75, 1.7725),
    (-35.09, 36.744035, None),  # 27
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
