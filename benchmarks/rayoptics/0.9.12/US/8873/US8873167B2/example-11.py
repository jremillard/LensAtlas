"""Wide-angle camera lens without ghost images, f/2.9, example 11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.14  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 0.00212, -0.0001581, 5.724e-06, -7.703e-08),
    4: (0.0, -0.000309, 1.417e-06, -5.268e-05, 0.0),
    11: (0.0, -0.00164, -2.525e-05, 0.0, 0.0),
    12: (0.0, 0.000506, -7.576e-06, 1.783e-07, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.25, 1.0, 1.73),  # 1
    (4.161, 3.0, None),
    (-22.981, 1.0, 1.54),
    (3.163, 0.949, None),
    (8.614, 3.446, 1.923),  # 5
    (-100.33, 1.023, None),
    (0.0, 0.892, None),
    (16.438, 3.491, 1.729),
    (-3.333, 0.5, 1.923),
    (-7.066, 0.1, None),  # 10
    (0.0, 1.918, 1.53),
    (-5.212, 5.5, None),
    (0.0, 0.5, 1.516),
    (0.0, 0.5, None),  # 14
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
