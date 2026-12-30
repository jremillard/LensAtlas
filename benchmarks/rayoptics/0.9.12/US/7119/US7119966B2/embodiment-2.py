"""Wide projector lens 11.65 mm, embodiment 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.58  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.35775e-05, -3.85714e-08, 5.14722e-11, -2.14256e-14),
    2: (0.0, 1.87132e-05, -6.03735e-08, 1.18156e-10, -9.0021e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (81.466, 4.0, 1.4918),  # 1
    (37.008, 6.82, None),
    (35.56, 2.8, 1.58913),
    (16.235, 9.53, None),
    (456.823, 2.4, 1.58913),  # 5
    (20.24, 8.35, None),
    (26.554, 4.92, 1.8061),
    (-180.497, 6.11, None),
    (60.757, 1.8, 1.58913),
    (12.249, 2.37, None),  # 10
    (16.128, 3.65, 1.69895),
    (48.223, 1.72, None),
    (0.0, 2.78, None),
    (-341.014, 7.07, 1.497),
    (-18.761, 1.89, None),  # 15
    (-19.52, 1.9, 1.84666),
    (25.684, 7.67, 1.497),
    (-21.689, 0.25, None),
    (60.515, 6.22, 1.497),
    (-35.791, 0.2, None),  # 20
    (59.234, 4.48, 1.80518),
    (-101.758, 3.5, None),
    (0.0, 26.0, 1.5168),
    (0.0, 1.0, None),
    (0.0, 3.0, 1.48749),  # 25
    (0.0, 2.65, None),  # 26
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
