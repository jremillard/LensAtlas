"""Projection lens, 8 elements, 5.415 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (8.8482, 8.54953e-06, -8.3976e-09, 4.93371e-12, -9.50487e-16),
    2: (-3.17949, 3.86429e-05, -2.9174e-08, 1.82533e-11, -1.17903e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (105.9039, 5.937, 1.49),  # 1
    (21.5083, 22.0921, None),
    (-80.9394, 2.6187, 1.74),
    (21.0825, 34.5463, None),
    (-87.7244, 6.1521, 1.7),  # 5
    (-47.5152, 49.0131, None),
    (34.1179, 5.2598, 1.66),
    (254.6714, 32.0888, None),
    (31.7858, 4.6021, 1.49),
    (-13.6281, 0.987, 1.81),  # 10
    (82.0294, 1.4804, None),
    (51.702, 6.9337, 1.49),
    (-27.0639, 3.8462, None),
    (96.4744, 2.9936, 1.85),
    (-56.5568, 4.4981, None),  # 15
    (0.0, 10.0, 1.52),
    (0.0, 3.0, None),
    (0.0, 3.0, 1.49),
    (0.0, 0.48, None),  # 19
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
