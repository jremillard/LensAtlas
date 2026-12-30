"""Camera lens, 9 elements, 29.02 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.966626, 5.74673e-05, 1.39554e-06, -4.71623e-08, 2.23239e-10),
    13: (-6.2351, -4.93924e-05, -1.61181e-07, -1.33657e-09, -2.49433e-11),
    14: (0.620925, 5.48865e-05, -9.5389e-08, -2.28298e-10, -1.68527e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (32.704, 0.7, 1.55332),  # 1
    (11.509, 0.77, None),
    (-119.484, 0.94, 1.85478),
    (-39.215, 5.0, None),
    (-26.95, 0.6, 1.7725),  # 5
    (-79.036, 1.46, None),
    (0.0, 10.97, None),
    (19.248, 3.83, 1.52249),
    (-34.893, 4.18, None),
    (-21.218, 0.7, 1.85478),  # 10
    (-139.045, 2.29, 1.497),
    (-24.26, 0.15, None),
    (39.372, 5.01, 1.55332),
    (-17.335, 4.01, None),
    (-262.821, 1.1, 1.95906),  # 15
    (-79.554, 0.7, 1.60311),
    (16.537, 30.21, None),  # 17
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
