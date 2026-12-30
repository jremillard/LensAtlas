"""Camera lens, 9 elements, 5.9 mm, f/2.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.41935, -5.4208e-05, -2.48263e-05, 7.57412e-07, -2.30755e-08),
    15: (0.0, -0.000394481, 7.14419e-07, 6.43089e-08, -2.58953e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (12.229, 1.2, 1.713),  # 1
    (6.993, 2.34, None),
    (11.666, 1.46, 1.51633),
    (5.0, 13.88, None),
    (12.778, 2.42, 1.8061),  # 5
    (-8.157, 0.8, 1.85026),
    (-32.381, 2.55, None),
    (0.0, 3.0, None),
    (15.291, 2.12, 1.497),
    (-6.828, 0.8, 1.68893),  # 10
    (-548.914, 0.63, None),
    (-9.532, 0.8, 1.71736),
    (12.818, 1.94, 1.83481),
    (-39.742, 0.1, None),
    (24.958, 1.95, 1.76802),  # 15
    (-13.517, 6.19, None),
    (0.0, 1.24, 1.5168),
    (0.0, 0.595739, None),  # 18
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
