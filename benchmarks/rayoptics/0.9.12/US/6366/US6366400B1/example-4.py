"""Folded eyepiece with relay lens for a head-mounted display, field 90 degrees, example 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.62  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.21787e-06, 5.9342e-10, -1.07595e-12, 1.00643e-15),
    5: (0.0, 1.21787e-06, 5.9342e-10, -1.07595e-12, 1.00643e-15),
    6: (0.0, -1.17105e-05, 1.07602e-07, -3.51782e-10, 7.34469e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 17.5, None),  # 1
    (1312.556, 17.5, 1.493),
    (-55.466, -17.5, "mirror"),
    (1312.556, 17.5, "mirror"),
    (-55.466, 2.5, None),  # 5
    (-50.363, 23.171, 1.7985),
    (-46.639, 1.905, None),
    (-18.492, 1.0, 1.6774),
    (47.231, 1.656, None),
    (-106.781, 19.968, 1.85),  # 10
    (-30.1, 0.1, None),
    (37.898, 28.0, 1.7545),
    (-39.152, 3.416, None),
    (-27.349, 1.0, 1.7985),
    (-48.314, 10.43, None),  # 15
    (23.648, 7.112, 1.6174),
    (-27.552, 0.1, None),
    (-26.817, 26.142, 1.8266),
    (-43.707, 6.0, None),  # 19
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
