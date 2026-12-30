"""Wide-angle lens, 7 elements, 1.237 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.062  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.0, -0.0155922, 0.00100313, -4.03468e-05, 6.46346e-07, 0.0, 0.0, -8.38726e-07),
    4: (-0.944427, 0.00679046, -0.00310156, 0.00108518, -0.000302745, -1.23572e-05, 7.33385e-06, -8.38726e-07),
    5: (5.8762, 0.000522192, 0.000542377, -0.000720133, 0.0, 0.0, 0.0, 3.54291e-06),
    6: (-25.9555, -0.0260863, 0.00989917, -0.00275212, 0.0, 0.0, 0.0, 3.54291e-06),
    8: (0.0, -0.000552288, -0.00733688, 0.00407958, -0.000580093, -4.3244e-05, -2.11347e-05, 3.54291e-06),
    9: (-0.775978, -0.0672479, -0.0061191, -2.84389e-05, -0.000369123, 8.41616e-05, 2.30042e-05, -1.57856e-05),
    10: (-0.775978, -0.0672479, -0.0061191, -2.84389e-05, -0.000369123, 8.41616e-05, 2.30042e-05, -1.57856e-05),
    11: (15.3266, -0.00330511, -0.00578117, 0.00584613, -0.0014392, -1.76028e-05, 9.24499e-05, -1.37651e-05),
    12: (-0.495214, -0.012227, 0.000419113, 0.000232737, -2.06449e-05, 1.43455e-09, 0.0, 0.0),
    13: (7.31804, 0.017114, -0.00495215, 0.000619075, -9.34095e-06, -1.84779e-09, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (12.7421, 0.7873, 1.8042),  # 1
    (4.8914, 2.8311, None),
    (4.776, 0.7528, 1.53345),
    (1.009, 1.8563, None),
    (6.7539, 2.5316, 1.6397),  # 5
    (-4.5979, 0.063, None),
    (0.0, 0.6509, None),
    (4.3278, 0.9999, 1.6397),
    (0.9568, 0.005, 1.56732),
    (0.9568, 1.9489, 1.53345),  # 10
    (-8.8333, 0.1001, None),
    (3.4477, 1.7619, 1.55332),
    (-7.9843, 1.3761, None),
    (0.0, 0.75, 1.5168),
    (0.0, 0.125, None),  # 15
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
