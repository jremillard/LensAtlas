"""Zoom lens, 12 elements, 9.36 to 69 mm, f/2.88 to 4.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.47  # no value depends on it

POSITIONS = {  # d5, d11, d18, d22, d24, d28
    1: (2.05413, 28.67091, 4.09762, 5.73479, 5.17856, 1.000021),
    2: (14.04899, 11.47892, 1.20272, 17.94303, 5.17856, 1.000136),
    3: (25.13447, 0.3, 1.00557, 21.88218, 5.17356, 1.005255),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (10.0, 5.0238e-05, -2.1825e-07, 1.3113e-09, -4.1676e-12),
    21: (3.5188, -0.00022332, 6.1982e-07, -1.3118e-09, -8.1686e-11),
}  # fmt: skip


def rows(d5, d11, d18, d22, d24, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (73.6667, 1.1, 1.84666),  # 1
        (37.988, 4.5, 1.755),
        (-824.1852, 0.1, None),
        (34.0886, 3.3, 1.497),
        (105.6423, d5, None),  # 5
        (-59.1801, 0.95, 1.7725),
        (10.497, 4.0, None),
        (-22.0824, 0.8, 1.6968),
        (68.0177, 0.1, None),
        (27.7359, 2.45, 1.84666),  # 10
        (-72.9332, d11, None),
        (0.0, 0.5, None),
        (15.1627, 2.35, 1.497),
        (-30.7859, 0.1, None),
        (14.1059, 3.5, 1.58913),  # 15
        (29.7859, 2.75, None),
        (-16.9676, 0.8, 1.83481),
        (25.0, d18, None),
        (-57.6997, 0.8, 1.84666),
        (42.5657, 0.1, None),  # 20
        (22.1806, 4.15, 1.58913),
        (-11.9098, d22, None),
        (20.1476, 2.0, 1.48749),
        (112.4017, d24, None),
        (0.0, 2.76, 1.5168),  # 25
        (0.0, 4.0, None),
        (0.0, 0.5, 1.5168),
        (0.0, d28, None),  # 28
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
