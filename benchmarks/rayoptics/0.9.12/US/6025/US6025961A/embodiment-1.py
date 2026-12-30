"""Zoom lens for a digital camera, 4 elements, 3.3 to 9.4 mm, f/3.49 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.16  # no value depends on it

POSITIONS = {  # d4, d9, d11
    1: (6.379, 0.8, 2.0001),
    2: (2.624, 2.937, 2.0003),
    3: (0.4, 6.55, 1.9995),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 0.0029913, 0.00084749, 0.00036478, -0.00016681, 5.0168e-05),
    4: (0.0, -0.0041853, 0.0024351, -0.0016835, 0.00051823, -4.9051e-05),
    8: (0.0, -0.0087194, -0.0011196, 0.00080124, -0.00041566, 3.9561e-05),
    9: (0.0, 0.0045693, -0.0064481, 0.0092357, -0.0050204, 0.0010223),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (8.963, 0.4, 1.6228),  # 1
        (1.935, 1.089, None),
        (14.624, 1.756, 1.84666),
        (458.663, d4, None),
        (0.0, 0.4, None),  # 5
        (2.565, 2.14, 1.48749),
        (-6.784, 0.1, None),
        (-12.365, 2.375, 1.84666),
        (54.65, d9, None),
        (0.0, 4.2, 1.54426),  # 10
        (0.0, d11, None),  # 11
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
