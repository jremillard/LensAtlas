"""Wide-angle projection lens with even light, 35 mm, F/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 3
EPD = 1.0  # no value depends on it
DISTANCE = 864.5035  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 4.9155e-05, 2.2463e-07, -5.7949e-09, 9.9282e-11, -6.8862e-13, 1.9504e-15),
    2: (0.0, 6.5098e-05, 5.6798e-07, 4.46e-09, -1.3934e-10, 1.6961e-12, 1.6243e-15),
    4: (0.0, -6.5098e-05, -5.6798e-07, -4.46e-09, 1.3934e-10, -1.6961e-12, -1.6243e-15),
    5: (0.0, -4.9155e-05, -2.2463e-07, 5.7949e-09, -9.9282e-11, 6.8862e-13, -1.9504e-15),
    13: (0.0, -2.3027e-06, -1.5752e-09, -6.6567e-13, -9.0928e-15, 1.7995e-17, -5.3345e-21),
    14: (0.0, 1.8696e-06, -5.2905e-09, -4.4993e-13, 4.0746e-16, 1.896e-18, 3.867e-21),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (22.6738, 6.0, 1.49354),  # 1
    (14.4544, 7.61, None),
    (0.0, 3.8714, None),
    (-14.4544, 6.0, 1.49354),
    (-22.6738, 0.5, None),  # 5
    (-43.2373, 5.0, 1.74795),
    (-30.2256, 0.2, None),
    (0.0, 6.0, 1.74795),
    (-51.6464, 10.5351, None),
    (-575.6311, 2.0, 1.81265),  # 10
    (32.7772, 23.5201, 1.51872),
    (-41.7643, 0.2, None),
    (43.4795, 13.5, 1.49354),
    (4001.641, 28.166, None),
    (0.0, 7.5, 1.52458),  # 15
    (0.0, 0.0144, None),  # 16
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
