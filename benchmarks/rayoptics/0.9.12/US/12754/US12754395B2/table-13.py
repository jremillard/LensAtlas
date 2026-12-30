"""Camera lens, 6 elements, 11.8 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.59  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.455237, -0.000987262, -0.00012827, -2.4e-05, -6e-06, 2.9038e-07, 7.06262e-08, 1.04953e-08, -3.32599e-11, 0.0),
    2: (-11.2829, -0.000883469, -0.000119835, -3.1e-05, -1e-05, 2e-06, 2.93841e-07, 2.40976e-09, 0.0, 0.0),
    3: (-1.4644, -0.000220182, 2.7e-05, -6e-06, -1e-06, -1e-06, 8.66004e-09, -4.52979e-09, -3.18003e-08, 6.46611e-08),
    4: (3.11879, -0.000104519, -6.1e-05, -2.7e-05, 4e-06, -6e-06, -2e-06, -1.57859e-08, 1.80364e-07, 1.90692e-07),
    5: (-99.0, -0.0010386, 2.4e-05, 4.3e-05, 2e-06, -3e-06, -1e-06, 1.97422e-07, 8.11374e-08, 6.71784e-08),
    6: (-0.556441, 0.000215577, -0.000221995, 5.4e-05, 1.8e-05, 2e-06, 2.69619e-07, -2.13165e-07, -1.85956e-08, 6.57249e-09),
    7: (-0.088443, 0.00040351, 0.000112159, 5.1e-05, 1.6e-05, 2e-06, 1e-06, 1.59132e-07, 0.0, 0.0),
    8: (0.26522, -0.000184176, 0.000206342, 5.1e-05, 3e-06, -4e-06, 4.40597e-07, 2.16543e-07, 0.0, 0.0),
    9: (-7.08972, 0.00439126, -0.000254833, -0.00026798, 7e-06, 4e-06, 3e-06, -2e-06, -1e-06, 4.0891e-07),
    10: (-5.11014, 0.00223334, -0.00147462, -0.000222545, 6e-05, -7e-06, -2.45934e-07, -1.65031e-07, -7.30703e-08, 2.09745e-07),
    11: (3.25616, -0.0177715, -0.00222507, 0.000660662, 0.000151582, -7e-06, -4e-06, -5e-06, 1e-06, 2e-06),
    12: (15.4771, -0.0316935, 0.00371137, -0.000224257, -1.90633e-05, 1.91388e-05, -2.75613e-06, -8.52058e-07, -9.31438e-08, 1.52511e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.3728, 0.8516, 1.537),  # 1
    (11.9749, 1.0766, None),
    (11.2614, 0.7576, 1.537),
    (10.7421, 0.5483, None),
    (30.077, 0.896, 1.537),  # 5
    (-3.218, 0.1, None),
    (-3.009, 0.8653, 1.679),
    (-5.1152, 0.4741, None),
    (-3.8904, 1.0, 1.668),
    (-3.3166, 0.8466, None),  # 10
    (-4.3576, 0.8, 1.537),
    (9.3111, 1.8991, None),
    (0.0, 0.11, 1.517),
    (0.0, 2.1648, None),  # 14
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
