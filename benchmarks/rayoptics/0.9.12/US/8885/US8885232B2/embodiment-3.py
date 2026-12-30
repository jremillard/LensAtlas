"""Document scanner lens, 6 elements, 26.071 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 4
EPD = 1.0  # no value depends on it
DISTANCE = 281.63  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -4.77071e-05, 6.8847e-07, -6.09547e-08, 1.06089e-09),
    12: (0.0, -0.000132931, 4.11198e-07, -1.60057e-09, 2.05348e-12),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (14.251, 3.623, 1.6779),  # 1
    (-17.969, 1.5, 1.5317),
    (30.27, 0.116, None),
    (0.0, 1.5, None),
    (-94.05, 2.496, 1.8467),  # 5
    (18.905, 0.2, None),
    (19.056, 10.0, 1.762),
    (-17.703, 4.0, None),
    (-9.086, 2.0, 1.5481),
    (-25.459, 7.147, None),  # 10
    (-15.442, 2.0, 1.5286),
    (-101.659, 2.289, None),  # 12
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
out["bf"] = focus(lens)
out["m"] = magnification(lens)
print(json.dumps(out))
