"""Camera lens, 9 elements, 1 mm, f/1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-1.0, -0.6992761, -0.003370715, -0.0006551471, -0.0001426178),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.65, 0.067, 1.626),  # 1
    (0.79, 0.136, None),
    (1.237, 0.09, 1.459),
    (0.891, 0.4705, None),
    (1.164, 0.537, 1.742),  # 5
    (-0.738, 0.061, 1.773),
    (-1.771, 0.0025, None),
    (0.827, 0.1045, 1.73),
    (1.015, 0.183, None),
    (-3.625, 0.0525, 1.492),  # 10
    (0.832, 0.183, None),
    (-1.216, 0.035, 1.847),
    (1.04, 0.2145, 1.787),
    (-1.04, 0.002, None),
    (3.735, 0.097, 1.788),  # 15
    (-1.7114, 0.9863, None),  # 16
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
