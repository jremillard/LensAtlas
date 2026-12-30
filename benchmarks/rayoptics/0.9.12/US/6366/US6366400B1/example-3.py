"""Folded eyepiece with relay lens for a head-mounted display, field 90 degrees, example 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.54  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.0666e-06, 6.31963e-10, -1.18029e-12, 9.63897e-16),
    5: (0.0, 1.0666e-06, 6.31963e-10, -1.18029e-12, 9.63897e-16),
    6: (0.0, -1.19331e-05, 6.1335e-08, -6.024e-11, 1.34171e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 17.5, None),  # 1
    (0.0, 17.5, 1.493),
    (-54.643, -17.5, "mirror"),
    (0.0, 17.5, "mirror"),
    (-54.643, 2.5, None),  # 5
    (-37.912, 26.439, 1.7985),
    (-34.068, 2.987, None),
    (-19.161, 1.1, 1.6668),
    (45.313, 4.098, None),
    (302.586, 18.62, 1.85),  # 10
    (-30.597, 0.1, None),
    (42.335, 26.447, 1.7545),
    (-33.823, 0.934, None),
    (-30.075, 1.0, 1.7985),
    (-204.302, 16.383, None),  # 15
    (20.19, 7.965, 1.7545),
    (-50.025, 0.129, None),
    (-46.853, 23.698, 1.8469),
    (0.0, 0.1, None),  # 19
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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
