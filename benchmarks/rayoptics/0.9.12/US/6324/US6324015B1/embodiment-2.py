"""Infrared f-theta lens for drilling circuit boards, 100 mm, f/4, 10.6 µm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (4.779, -1.787e-07, -3.659e-11, 4.576e-15, -1.651e-18),
    4: (3.174, 2.284e-07, -1.121e-11, -1.191e-14, 2.557e-19),
    6: (-2.056, 2.004e-08, 7.04e-13, -3.55e-17, 4.456e-20),
    7: (0.0, 2.967e-08, -1.581e-13, -5.356e-16, 1.611e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (107.305, 6.8, 2.403),  # 1
    (142.057, 11.6, None),
    (-104.489, 11.6, 2.403),
    (-199.37, 29.8, None),
    (-6388.903, 15.2, 4.003),  # 5
    (-193.332, 1.0, None),
    (2363.909, 11.8, 2.403),
    (320.612, 95.111, None),  # 8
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
