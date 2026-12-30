"""Retrofocus wide-angle lens, 11 elements, 17.3 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.87  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.51989e-05, 2.25528e-08, -2.51574e-11, 3.21205e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (35.43, 2.5, 1.6968),  # 1
    (17.531, 6.8, None),
    (35.8, 5.3, 1.493),
    (36.5, 0.15, None),
    (21.591, 1.5, 1.6968),  # 5
    (10.2174, 6.0, None),
    (300.0, 8.0, 1.60342),
    (-46.177, 1.5, None),
    (124.799, 7.0, 1.60342),
    (-14.3706, 1.1, None),  # 10
    (-13.0615, 1.0, 1.6968),
    (-36.637, 2.3, None),
    (67.788, 3.7, 1.6968),
    (-129.82, 1.0, 1.66672),
    (55.651, 1.2, None),  # 15
    (-51.303, 1.0, 1.92286),
    (29.3603, 4.5, 1.48749),
    (-15.9063, 0.15, None),
    (-340.986, 3.2, 1.7725),
    (-23.448, 36.2, None),  # 20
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
