"""Camera lens, 5 elements, 30.9 mm, f/4.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.29731, 0.0002195342, 8.913553e-06, 5.892245e-07, -3.839576e-08, 2.956529e-09, -1.237125e-10),
    2: (0.0, 0.0005759507, 5.075955e-06, -9.299936e-07, 2.318091e-08, -9.631075e-10, 0.0),
    5: (1.1247, -0.0003492504, 1.598443e-05, -1.128265e-05, 8.132423e-07, -3.47828e-08, 0.0),
    7: (-4.91678, -0.0007364736, -2.555133e-05, 1.123202e-05, -4.399559e-07, -6.896701e-08, 7.195172e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.002, 2.3, 1.59201),  # 1
    (-11.229, 0.05, None),
    (-13.451, 0.7, 1.6727),
    (15.222, 1.566, None),
    (18.014, 2.115, 1.65037),  # 5
    (-8.016, 0.05, None),
    (-12.483, 0.38, 1.63492),
    (14.092, 0.195, None),
    (70.782, 0.8, 1.5441),
    (7.459, 15.892, None),  # 10
    (0.0, 0.11, 1.5168),
    (0.0, 1.805, None),  # 12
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
