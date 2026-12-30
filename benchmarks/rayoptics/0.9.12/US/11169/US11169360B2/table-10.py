"""Miniature camera lens, 5 elements, 5.56 mm, f/2.67. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.1679, -0.0015443, 0.13568, -0.66622, 2.0385, -3.9189, 4.7932, -3.6121, 1.5322, -0.2807),
    2: (99.0, 0.13887, -0.40125, 1.4187, -4.3825, 9.7998, -14.395, 13.049, -6.6181, 1.4342),
    3: (82.0781, 0.10709, -0.36251, 0.74871, -0.83816, 0.213, 0.99784, -1.9762, 1.6269, -0.5193),
    4: (3.7458, -0.010296, -0.24768, 1.3181, -5.8273, 22.035, -53.967, 79.28, -64.086, 21.942),
    5: (53.9909, -0.055188, -0.017168, 0.45043, -1.4416, 4.52, -7.973, 6.806, -2.0444, -0.2024),
    6: (8.5361, 0.010298, -0.30702, 2.3762, -9.5315, 24.987, -41.131, 40.797, -22.33, 5.1988),
    7: (99.0, 0.0041838, 0.013901, -0.11265, 0.36148, -0.51416, 0.4376, -0.23702, 0.073439, -0.0096025),
    8: (-35.21, -0.0039837, 0.03537, -0.083153, 0.13928, -0.12319, 0.078192, -0.03867, 0.011506, -0.0013954),
    9: (-0.2639, -0.13228, 0.11678, -0.11912, 0.097756, -0.056847, 0.02196, -0.0051636, 0.00066032, -3.5143e-05),
    10: (60.6008, -0.13815, 0.10055, -0.066963, 0.029015, -0.0081698, 0.0015052, -0.00018356, 1.4835e-05, -6.4184e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.498, 0.6897, 1.54),  # 1
    (-112.2532, 0.1102, None),
    (10.1038, 0.285, 1.67),
    (2.1839, 0.2605, None),
    (9.5515, 0.3, 1.55),  # 5
    (5.4027, 0.3812, None),
    (-59.2435, 0.3753, 1.67),
    (-6.6612, 1.6431, None),
    (-3.1489, 0.349, 1.54),
    (18.3223, 0.0748, None),  # 10
    (0.0, 0.3, 1.52),
    (0.0, 0.5312, None),  # 12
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
