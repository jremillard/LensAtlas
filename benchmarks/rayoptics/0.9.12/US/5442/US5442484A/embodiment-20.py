"""Projection television lens with gap for a mirror, 41 mm F/4.5, embodiment 20. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (205.302614, -1.43209e-07, 4.36306e-11, 3.52016e-15, 4.59394e-18),
    16: (2243.146704, 3.01114e-07, 3.95417e-12, 2.12312e-14, 5.05731e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (217.01481, 13.73, 1.6968),  # 1
    (823.26087, 0.1, None),
    (155.37376, 2.2, 1.61293),
    (57.95555, 21.52, None),
    (318.80893, 2.2, 1.63854),  # 5
    (65.59215, 97.0, None),
    (635.45623, 7.0, 1.80518),
    (-123.42112, 5.29, None),
    (0.0, 65.49, None),
    (-66.86998, 2.2, 1.80518),  # 10
    (113.84212, 24.08, 1.713),
    (-60.77909, 0.1, None),
    (142.83715, 16.21, 1.6968),
    (-180.0848, 0.1, None),
    (-1125.93847, 2.2, 1.5254),  # 15
    (-3193.16731, 20.0, None),
    (0.0, 71.0, 1.5168),
    (0.0, 16.51368, None),  # 18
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
