"""Zoom lens, 17 elements, 18.5398 to 194.932 mm, f/3.6232 to 6.3201. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.93  # no value depends on it

POSITIONS = {  # d5, d13, d24, d32
    1: (1.737, 27.1439, 7.7166, 43.6507),
    2: (25.4245, 11.1512, 2.0802, 77.3929),
    3: (48.1678, 1.8022, 1.2391, 97.9385),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -1.33473e-05, 1.7723e-07, -5.18213e-09, 6.79789e-12),
    9: (0.0, -5.52099e-05, 7.51859e-08, -5.23026e-09, 1.30884e-11),
    21: (0.0, 1.10042e-05, -1.57968e-08, 3.75737e-10, -2.06912e-12),
    25: (0.0, 2.65603e-05, -4.45369e-07, -4.33119e-09, 2.06376e-11),
    26: (0.0, 6.90461e-05, -3.96186e-07, -4.53212e-09, 2.55274e-11),
}  # fmt: skip


def rows(d5, d13, d24, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (76.1896, 1.2, 1.84666),  # 1
        (51.0623, 6.6, 1.497),
        (-2199.353, 0.2, None),
        (50.7015, 4.4, 1.51742),
        (191.3145, d5, None),  # 5
        (112.9542, 1.1, 1.83481),
        (11.5356, 6.45, None),
        (-25.5345, 1.0, 1.535),
        (253.4659, 0.2, None),
        (53.6438, 4.2, 1.80518),  # 10
        (-22.7346, 0.45, None),
        (-19.1805, 0.7, 1.7725),
        (-303.7382, d13, None),
        (0.0, 0.9, None),
        (32.6128, 3.5, 1.48749),  # 15
        (-32.7476, 1.9584, None),
        (23.421, 3.2, 1.48749),
        (-110.3197, 0.7124, None),
        (-39.7524, 0.8, 1.84666),
        (-279.6236, 1.981, None),  # 20
        (-48.9769, 0.2, 1.5146),
        (-47.3943, 0.7, 1.834),
        (17.7265, 3.0, 1.80518),
        (275.6367, d24, None),
        (73.6976, 1.2, 1.535),  # 25
        (89.7986, 0.4, None),
        (42.8259, 5.4, 1.5168),
        (-19.5559, 0.2, None),
        (-36.536, 0.8, 1.90366),
        (30.86, 0.3, None),  # 30
        (36.2216, 4.5, 1.61293),
        (-33.827, d32, None),  # 32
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
