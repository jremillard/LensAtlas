"""Wide-angle lens, 6 elements, 21.15 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -5.6299e-06, -1.4684e-08, -6.4865e-11, 1.8261e-13),
    9: (0.0, 3.2302e-05, 8.478e-07, -2.7757e-08, 3.334e-10),
    11: (0.0, 6.4096e-05, -2.5094e-07, 1.1385e-09, 9.2702e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (21.9601, 2.0, 1.6516),  # 1
    (11.8035, 18.104, None),
    (21.5082, 2.824, 1.7859),
    (-34.1116, 0.8, 1.58267),
    (-413.1548, 1.063, None),  # 5
    (0.0, 1.271, None),
    (-31.4484, 2.2, 1.72151),
    (13.9583, 3.058, 1.755),
    (-20.9744, 15.141, None),
    (-10.1789, 1.65, 1.48749),  # 10
    (-16.2012, 7.069336, None),  # 11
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
