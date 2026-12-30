"""Camera lens, 6 elements, 4.63 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    6: (-1.0, 0.0055874231, -0.0010065671, 0.00019671317, -0.00064928315, -9.2704708e-05, 3.3852922e-05, 3.4408043e-06, 5.7233182e-06),
    7: (-1.0, 0.00013188541, -0.0013372053, -0.0029735562, 0.0005542293, 0.00054786705, -0.00037836793, 7.7273291e-05, -1.4400348e-05),
    8: (-4.1504, -0.0032542152, -0.0045873432, 0.0002310491, -0.00023219224, -6.7353535e-05, 8.4539828e-06, -9.3218888e-06, -1.546293e-05),
    10: (-1.0, 0.00056261784, 0.0042230406, 0.00022290216, -0.00021074218, -2.9656625e-05, 0.00011965457, 0.0, 0.0),
    11: (-1.0, -0.0045301926, 0.0092119493, 0.0011385821, -0.0020813184, -0.00086447582, 0.00037903492, 0.0, 0.0),
    12: (-1.0, -0.016428603, 0.014388018, -0.0050293255, -0.0015891795, -0.00024484457, 0.00011064799, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-16.4518, 1.00005, 1.5891),  # 1
    (3.2368, 1.72555, None),
    (8.1572, 3.00019, 1.883),
    (-5.7689, 2e-05, None),
    (0.0, 0.68002, None),  # 5
    (-4.8649, 0.7, 1.6336),
    (7.0313, 0.15, None),
    (3.7415, 2.30004, 1.5339),
    (-4.0068, 0.2, None),
    (-10000.0, 1.80007, 1.5339),  # 10
    (-13.4756, 0.50037, None),
    (-9.1347, 0.7, 1.6336),
    (0.0, 2.9, None),
    (0.0, 0.55, 1.5168),
    (0.0, 0.41914, None),  # 15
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
