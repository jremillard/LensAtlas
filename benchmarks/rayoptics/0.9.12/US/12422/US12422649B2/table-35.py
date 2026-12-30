"""Camera lens, 5 elements, 15.618 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.78  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (71.6939, -0.00049603, 1.5165e-06, -4.7359e-08, 5.9392e-09, -3.4119e-11),
    2: (99.0, -0.00031818, 4.598e-06, 1.5661e-07, -4.4997e-09, 2.2727e-10),
    9: (5.3926, -0.001696, -1.4345e-05, -5.267e-07, 4.0181e-08, -1.3345e-09),
    10: (0.0413, -0.0019489, -1.5998e-05, -7.3128e-07, 8.1147e-08, -3.7743e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-47.5994, 2.8826, 1.59),  # 1
    (-52.7269, 0.5, None),
    (0.0, 1.3487, None),
    (16.5369, 2.637, 1.62),
    (-12.5699, 0.5, None),  # 5
    (-14.4792, 1.9289, 1.65),
    (7.2294, 4.533, 1.72),
    (-19.2769, 2.4498, None),
    (13.5148, 2.97, 1.6),
    (5.3, 1.5127, None),  # 10
    (0.0, 1.05, 1.52),
    (0.0, 3.2098, None),  # 12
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
