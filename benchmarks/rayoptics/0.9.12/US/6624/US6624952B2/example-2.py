"""Rear projection lens with a prism that folds the light, 13.24 mm F/2.5, example 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.66  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, 2.28136e-05, -3.29055e-08, 3.33793e-11, -2.12345e-14, 6.13134e-18),
    6: (0.0, 1.86529e-05, -3.22858e-08, 1.46371e-11, -1.47111e-14, 0.0),
    15: (0.0, 1.72213e-05, 1.65336e-08, -4.44824e-12, -1.47111e-14, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (78.48363, 5.0, 1.713),  # 1
    (45.53334, 16.6455, None),
    (85.56743, 4.2, 1.713),
    (34.62236, 12.4373, None),
    (0.0, 5.6, 1.493),  # 5
    (43.44115, 21.7816, None),
    (0.0, 70.0, 1.5168),
    (0.0, 2.8585, None),
    (-263.50494, 10.0, 1.744),
    (-84.41499, 0.1, None),  # 10
    (43.87893, 4.8899, 1.744),
    (106.34112, 20.1236, None),
    (0.0, 16.3002, None),
    (-25.19628, 5.0, 1.493),
    (-28.55819, 0.1, None),  # 15
    (-140.89722, 6.8927, 1.4931),
    (-24.11536, 0.1, None),
    (-56.50237, 7.3511, 1.48749),
    (-21.95444, 3.0, 1.80518),
    (96.28707, 1.1447, None),  # 20
    (103.8372, 10.0, 1.4931),
    (-35.9746, 0.1, None),
    (198.39144, 6.6617, 1.80518),
    (-67.14422, 2.52, None),
    (0.0, 30.0, 1.62041),  # 25
    (0.0, 8.796353, None),  # 26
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
