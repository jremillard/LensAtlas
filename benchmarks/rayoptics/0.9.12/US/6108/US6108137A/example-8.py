"""Zoom lens for a compact camera, 7 elements, 39 to 136 mm, f/4.34 to 11.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (1.5, 17.927, 8.0829),
    2: (12.1119, 8.4813, 30.8947),
    3: (19.6406, 4.1993, 50.1885),
    4: (23.378, 1.3, 74.3211),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.0788, 6.0564e-05, 4.7708e-08, 4.1234e-09, -3.9596e-10),
    11: (-10.0, 1.7812e-05, -6.2297e-08, 6.9236e-10, -7.0894e-13),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-32.6598, 1.0, 1.8061),  # 1
        (-59.9918, 0.1, None),
        (39.5881, 2.3, 1.48749),
        (-49.8392, d4, None),
        (0.0, 2.5, None),  # 5
        (-13.1469, 2.0, 1.48749),
        (34.1057, 0.1, None),
        (14.5238, 3.0, 1.8045),
        (8.2641, 3.2, 1.60602),
        (-14.8825, d10, None),  # 10
        (-48.5641, 2.0, 1.82027),
        (-36.6651, 3.8, None),
        (-14.9764, 1.0, 1.62041),
        (635.3229, d14, None),  # 14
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
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
