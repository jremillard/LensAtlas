"""Camera lens, 5 elements, 14.998 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.75  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.815, -0.0006459, -5.056e-06, -3.758e-09, 2.225e-09, -9.047e-11),
    2: (0.149, -0.0009153, -8.228e-06, 1.335e-08, 4.669e-09, -3.13e-10),
    9: (-4.667, -0.001885, -8.22e-06, 1.75e-06, -1.099e-07, 3.997e-09),
    10: (-7.876, -0.0001707, -7.27e-05, 5.164e-06, -1.965e-07, 2.063e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (9.5243, 2.2269, 1.6),  # 1
    (6.8709, 2.0045, None),
    (0.0, 5.0315, None),
    (10.6992, 2.9685, 1.62),
    (59.6242, 1.148, None),  # 5
    (10.5775, 4.237, 1.62),
    (-13.6655, 3.7994, 1.73),
    (99.987, 2.1659, None),
    (-27.447, 4.3991, 1.69),
    (50.4412, 0.5941, None),  # 10
    (0.0, 1.05, 1.52),
    (0.0, 1.5084, None),  # 12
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
