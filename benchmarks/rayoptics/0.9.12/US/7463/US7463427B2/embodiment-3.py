"""Zoom lens, 12 elements, 1.66 to 16.57 mm, f/1.75 to 2.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.083  # no value depends on it

POSITIONS = {  # d9, d14, d17, d21
    1: (0.6695, 11.5083, 3.6681, 4.8648),
    2: (7.2471, 4.9262, 1.9519, 6.5809),
    3: (11.3733, 0.8, 1.4864, 7.0464),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -5.4e-06, 1.8e-07, -6.2e-09, 1.2e-10),
    15: (0.0, -0.00033, -6.8e-05, 8.6e-06, -4.8e-07),
    18: (0.0, -0.0015, 3.7e-05, -8.2e-06, 5.8e-07),
}  # fmt: skip


def rows(d9, d14, d17, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (-28.447, 0.8, 1.883),  # 1
        (23.1427, 1.6311, None),
        (0.0, 7.158, 1.83481),
        (-16.6167, 0.3103, None),
        (22.9139, 0.6, 1.84666),  # 5
        (11.9511, 1.9324, 1.58913),
        (35.9589, 0.1, None),
        (11.7395, 1.9198, 1.6935),
        (79.5152, d9, None),
        (9.8681, 0.6, 1.883),  # 10
        (4.0479, 1.7056, None),
        (-4.6659, 0.6353, 1.7725),
        (4.4788, 1.119, 1.84666),
        (741.4375, d14, None),
        (7.8454, 1.3359, 1.58313),  # 15
        (-78.4964, 1.0464, None),
        (0.0, d17, None),
        (8.6702, 0.7772, 1.58313),
        (0.0, 0.55, 1.84666),
        (6.1465, 1.6626, 1.6968),  # 20
        (-7.7211, d21, None),
        (0.0, 0.81, 1.5168),
        (0.0, 0.3, None),  # 23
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
