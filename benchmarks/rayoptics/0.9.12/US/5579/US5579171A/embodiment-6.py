"""Zoom lens, 15 elements, 36 to 131 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d15, d21, d28
    1: (2.6187, 18.0101, 12.0141, 38.79428),
    2: (28.8398, 2.0865, 8.3941, 58.8282),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -4.2831e-06, -3.653e-08, 1.6545e-10, -4.7535e-13),
}  # fmt: skip


def rows(d7, d15, d21, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (0.0, 2.5, 1.5168),  # 1
        (0.0, 0.8, None),
        (115.74, 1.8, 1.804581),
        (58.2897, 9.3, 1.518601),
        (-162.344, 0.1, None),  # 5
        (37.7114, 5.3, 1.620409),
        (74.1044, d7, None),
        (71.9757, 0.03, 1.49712),
        (71.9757, 1.47, 1.772789),
        (15.0513, 5.8, None),  # 10
        (-25.8491, 2.7, 1.804581),
        (-19.5436, 1.2, 1.748099),
        (70.403, 0.5, None),
        (38.5886, 2.8, 1.860741),
        (419.4661, d15, None),  # 15
        (0.0, 1.3, None),
        (87.1471, 2.9, 1.5168),
        (-61.073, 0.1, None),
        (27.3255, 6.3, 1.51835),
        (-25.0149, 1.5, 1.80384),  # 20
        (-1746.1922, d21, None),
        (35.4963, 5.3, 1.518601),
        (-42.1821, 1.9, None),
        (252.1109, 1.5, 1.80384),
        (16.4778, 7.0, 1.61293),  # 25
        (-57.6121, 4.0, None),
        (-17.0684, 1.5, 1.772789),
        (-36.4655, d28, None),  # 28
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
print(json.dumps(out))
