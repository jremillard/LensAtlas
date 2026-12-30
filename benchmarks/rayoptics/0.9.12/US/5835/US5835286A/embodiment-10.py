"""Camera lens, 10 elements, 55 mm, f/1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.8172e-06, -8.8412e-10, -7.3022e-13, 4.2697e-16),
    14: (0.0, -4.2488e-06, 1.7953e-09, -3.8059e-12, 6.7781e-15),
    16: (0.0, 8.4055e-06, -1.1207e-09, 1.5575e-11, 1.8379e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (45.1179, 10.9176, 1.6968),  # 1
    (301.949, 0.1, None),
    (56.3954, 8.8298, 1.84666),
    (-184.3264, 2.4, 1.7552),
    (25.1449, 10.5528, None),  # 5
    (-112.2739, 2.4, 1.6668),
    (30.6778, 9.8, 1.7725),
    (-265.6339, 1.2313, None),
    (0.0, 3.9422, None),
    (-98.7282, 2.4, 1.65446),  # 10
    (50.5378, 8.8278, 1.7725),
    (-91.0692, 0.1, None),
    (50.8728, 6.8935, 1.7725),
    (-1151.313, 9.7788, None),
    (83.7471, 7.8372, 1.7725),  # 15
    (1740.4237, 6.0231, None),
    (-33.778, 2.4, 1.58921),
    (1443.2031, 6.991157, None),  # 18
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
