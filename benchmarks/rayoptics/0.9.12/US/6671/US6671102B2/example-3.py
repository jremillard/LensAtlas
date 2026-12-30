"""Wide-angle projection lens, 26.9 mm, F/1.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 550.0  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (-0.4592, 3.775e-06, 2.799e-08, -9.221e-11, 4.848e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (35.0, 7.98, 1.699),  # 1
    (146.613, 0.15, None),
    (28.222, 1.55, 1.489),
    (16.137, 7.26, None),
    (-83.696, 1.2, 1.61),  # 5
    (19.75, 4.39, None),
    (350.088, 15.38, 1.839),
    (-60.896, 7.91, None),
    (25.276, 6.15, 1.699),
    (-56.321, 1.76, None),  # 10
    (185.058, 1.2, 1.677),
    (21.683, 7.11, None),
    (-16.112, 1.05, 1.694),
    (54.741, 6.81, 1.615),
    (-27.483, 0.1, None),  # 15
    (-73.091, 3.93, 1.527),
    (-25.0941028858, 0.1, None),
    (41.462, 6.3, 1.661),
    (-72.28, 2.89, None),
    (0.0, 25.61, 1.518),  # 20
    (0.0, 0.09, None),
    (0.0, 0.23, 1.763),
    (0.0, 0.09, None),
    (0.0, 0.5, 1.542),
    (0.0, 0.09, None),  # 25
    (0.0, 0.37, 1.462),
    (0.0, 7.42029, None),  # 27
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
