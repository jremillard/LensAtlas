"""Zoom lens, 6 elements, 36.5 to 110.02 mm, f/3.9 to 11.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12
    1: (16.9, 6.23696),
    2: (8.71, 29.281846),
    3: (3.2, 76.013791),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (2834.2, -3.34e-05, 5.7291e-08, 1.6163e-09, -1.0465e-11),
    4: (0.0, 1.5748e-05, 6.9817e-07, -2.9765e-10, 3.2969e-11),
    5: (-44.205, -2.1628e-05, 4.1061e-07, -1.4205e-08, 1.9793e-10),
    9: (4.056, 0.00011554, 9.2151e-07, -8.6869e-09, 8.9755e-11),
    10: (343.06, -1.569e-05, 1.9788e-06, -2.3551e-08, 1.5734e-10),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (617.712, 2.5, 1.525),  # 1
        (-67.789, 0.8, None),
        (-25.927, 1.6, 1.583),
        (3080.943, 4.38, None),
        (88.877, 2.0, 1.525),  # 5
        (-79.351, 0.5, None),
        (868.646, 4.04, 1.51823),
        (-15.731, d8, None),
        (-82.342, 2.2, 1.525),
        (-83.781, 6.7, None),  # 10
        (-11.2, 1.5, 1.713),
        (-28.36, d12, None),  # 12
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
