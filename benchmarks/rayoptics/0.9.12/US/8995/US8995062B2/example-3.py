"""Compact projection lens f/1.61, 21 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it
DISTANCE = 1581.9  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    11: (1.988726, -5.2176515e-05, 4.676203e-08, 3.3210721e-10, -1.3580064e-10, 1.1674497e-12, -5.0372652e-15),
    12: (0.0, 7.2446e-06, 6.633185e-07, -2.6198413e-09, -9.2207049e-11, 9.1436803e-13, -5.9069863e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (16.92829, 4.24386, 1.8348),  # 1
    (60.21584, 2.929387, None),
    (40.40174, 1.5, 1.48749),
    (7.474034, 5.820551, None),
    (0.0, 2.494573, None),  # 5
    (-9.536645, 1.416593, 1.84665),
    (17.77457, 6.397807, 1.8348),
    (-14.68224, 0.524664, None),
    (29.49231, 6.843086, 1.8348),
    (-31.83892, 0.349776, None),  # 10
    (20.28873, 2.098468, 1.53116),
    (15.9781, 3.304574, None),
    (0.0, 17.5, 1.5168),
    (0.0, 1.0, None),
    (16.76973, 3.63, 1.58913),  # 15
    (41.12506, 1.4, None),
    (0.0, 0.7, 1.51633),
    (0.0, 0.0, None),  # 18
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
out["m"] = magnification(lens)
print(json.dumps(out))
