"""Wide angle projection television lens, 77.96 mm F/0.947, example 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 1013.786  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -1.0773e-06, -4.8121e-10, 5.9208e-14, 2.1144e-17, 1.4723e-21, -4.3679e-25),
    2: (0.0, -1.0861e-07, 3.735e-10, -6.2577e-13, 8.0409e-16, -4.1164e-19, 7.6817e-23),
    3: (0.0, 1.3182e-06, 6.1627e-11, -1.0535e-13, -4.3847e-17, -1.3007e-20, -3.4893e-24),
    4: (0.0, 1.1142e-06, -4.4386e-10, 6.7432e-14, -3.2528e-17, -2.0555e-20, 2.5439e-24),
    7: (0.0, 1.0338e-06, -2.0472e-10, 4.4943e-14, 1.5481e-16, 7.4959e-20, -5.232e-23),
    8: (0.0, 4.8285e-07, 7.7793e-12, -8.2828e-13, 5.091e-16, 2.1783e-19, -2.9646e-22),
    9: (0.0, -1.8051e-07, -4.0326e-09, 7.9917e-12, -1.079e-14, 7.0376e-18, -1.6617e-21),
    10: (0.0, -9.8972e-08, 1.1325e-09, -4.1976e-12, 6.467e-15, -4.7219e-18, 1.5976e-21),
    11: (0.0, -5.6916e-06, 1.2933e-08, -2.4494e-11, 2.52e-14, -1.3291e-17, 2.6766e-21),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (87.7951, 8.0, 1.49354),  # 1
    (168.2725, 15.09215, None),
    (-157.3325, 9.0, 1.49354),
    (-117.4165, 1.0, None),
    (80.2943, 28.0, 1.64128),  # 5
    (-158.5687, 1.0, None),
    (472.2124, 5.0, 1.49354),
    (124.9835, 7.93515, None),
    (12630.6299, 8.0, 1.49354),
    (-115.8354, 25.07228, None),  # 10
    (-46.2755, 4.0, 1.49354),
    (-45.0, 10.0, 1.433),
    (0.0, 13.0, 1.56),
    (-350.0, 0.0, None),  # 14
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
