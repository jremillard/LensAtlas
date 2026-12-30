"""Camera lens, 8 elements, 28.2 mm, f/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d14
    1: (16.78429,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.8747, -3.3198e-05, -6.4326e-07, 2.2068e-08, -3.1662e-10),
    12: (0.528, -9.342e-05, 1.4922e-06, -7.0629e-08, 7.4218e-10),
}  # fmt: skip


def rows(d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-22.251, 1.3, 1.54814),  # 1
        (37.536, 0.05, None),
        (11.759, 3.39, 1.72593),
        (-13.236, 0.8, 1.75054),
        (-29.401, 1.0, None),  # 5
        (0.0, 2.3, None),
        (-9.41, 0.9, 1.48749),
        (101.51, 0.05, None),
        (56.392, 3.5, 1.8346),
        (-7.615, 0.8, 1.79341),  # 10
        (-15.887, 3.1, None),
        (-9.329, 0.1, 1.5194),
        (-8.968, 0.9, 1.61293),
        (-18.232, d14, None),  # 14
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
print(json.dumps(out))
