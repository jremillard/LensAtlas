"""Zoom lens, 7 elements, 6.42002 to 18.48966 mm, f/1.8657 to 3.3907. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.32  # no value depends on it

POSITIONS = {  # d3, d9, d11, d13, d17
    1: (15.06615, 2.266, 2.3547, 3.40002, 0.49999),
    2: (7.17979, 6.47996, 2.37949, 2.48924, 0.49993),
    3: (2.39997, 11.11473, 3.15731, 1.66172, 0.4999),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-6.5076, 0.0, 7.3145e-07, 3.2389e-09),
    3: (-10.1897, 0.00025563, -1.1974e-06, 4.2009e-08),
    5: (-1.8853, -0.00028576, 2.3333e-06, 0.0),
    6: (-79.0789, -0.00033949, 5.6336e-06, 0.0),
    9: (-0.1243, -0.0020875, 8.0147e-05, -1.7393e-05),
    10: (0.0, -0.00040527, 6.6267e-06, 0.0),
    12: (0.0, -0.0003024, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d11, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-12.9349, 0.8, 1.497),  # 1
        (14.0068, 0.4202, 1.63494),
        (26.1436, d3, None),
        (0.0, 0.3, None),
        (9.3008, 1.7362, 1.83481),  # 5
        (-22.3575, 0.0791, None),
        (5.7732, 1.5976, 2.04),
        (12.2011, 0.15, 1.9068),
        (3.2973, d9, None),
        (-28.7396, 0.5, 1.73077),  # 10
        (57.8428, d11, None),
        (88.1385, 1.33, 1.883),
        (-9.6, d13, None),
        (0.0, 0.5, 1.54771),
        (0.0, 0.5, None),  # 15
        (0.0, 0.5, 1.51633),
        (0.0, d17, None),  # 17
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
