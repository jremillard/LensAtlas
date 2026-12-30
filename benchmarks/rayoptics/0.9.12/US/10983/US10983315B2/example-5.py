"""Camera lens, 7 elements, 35.91 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 435.8  # nm
STOP = 6
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -7.6176e-05, -5.2215e-08, -4.1896e-09, 4.7502e-13),
    5: (0.0, -7.5876e-05, -5.2454e-08, -4.2425e-09, 5.0437e-12),
    9: (0.0, 8.3111e-05, 1.129e-07, -6.7559e-11, 5.8465e-12),
    11: (0.0, -6.8949e-05, 1.9512e-07, -4.615e-10, 4.9411e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (16.662, 5.02, 2.001),  # 1
    (212.406, 0.9, 1.89286),
    (15.827, 1.67, None),
    (61.177, 1.9, 1.85135),
    (1125.069, 0.67, None),  # 5
    (0.0, 8.33, None),
    (-13.016, 0.9, 1.72825),
    (-242.788, 6.46, 1.85135),
    (-14.291, 0.15, None),
    (344.603, 6.81, 1.83481),  # 10
    (-86.277, 1.0, None),
    (-38.941, 1.63, 1.64769),
    (-152.656, 15.044217, None),  # 13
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
out["bf"] = focus(lens)
print(json.dumps(out))
