"""Projection television lens with gap for a mirror, 41 mm F/4.5, embodiment 13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (100.776415, 2.83045e-08, 6.46495e-11, 9.12131e-15, 6.86409e-18),
    16: (-2000.0, 3.8023e-07, 4.47362e-11, 3.44526e-14, 4.32562e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (208.10985, 18.0, 1.6968),  # 1
    (760.71289, 0.2, None),
    (193.5054, 5.0, 1.61293),
    (59.27085, 21.03, None),
    (342.67312, 4.0, 1.63854),  # 5
    (70.22761, 95.0, None),
    (334.13001, 14.0, 1.69894),
    (-110.66841, 3.3, None),
    (0.0, 54.88, None),
    (-61.04168, 11.64, 1.84666),  # 10
    (158.38334, 26.0, 1.6968),
    (-60.4816, 0.2, None),
    (128.04196, 23.0, 1.62299),
    (-141.07358, 0.2, None),
    (-517.11596, 3.0, 1.49154),  # 15
    (-1346.4762, 20.0, None),
    (0.0, 70.0, 1.49154),
    (0.0, 1.0, 1.5168),
    (0.0, 16.34647, None),  # 19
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
