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
    5: (0.0, 1.1426e-05, 3.996e-09, -1.2456e-11, 9.6532e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (63.34, 10.0, 1.6031),  # 1
    (83.78, 0.15, None),
    (42.29, 3.1, 1.6975),
    (20.9, 9.7, None),
    (38.34, 1.7, 1.6968),  # 5
    (19.32, 6.5, None),
    (33.72, 1.3, 1.6935),
    (17.18, 5.98, None),
    (0.0, 1.8, 1.5163),
    (0.0, 0.8, None),  # 10
    (75.66, 1.5, 1.6968),
    (13.08, 7.4, 1.6034),
    (-85.24, 0.15, None),
    (35.39, 0.9, 1.7725),
    (11.18, 1.14, None),  # 15
    (13.62, 6.0, 1.5762),
    (869.4, 2.5, None),
    (1670.09, 5.4, 1.5112),
    (-31.15, 0.2, None),
    (116.28, 5.4, 1.699),  # 20
    (-18.13, 2.15, 1.5955),
    (55.04, 1.15, None),
    (-89.41, 0.8, 1.9229),
    (28.23, 5.1, 1.4875),
    (-16.7, 0.15, None),  # 25
    (563.73, 2.75, 1.7725),
    (-39.93, 36.932081, None),  # 27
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
