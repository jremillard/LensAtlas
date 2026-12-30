"""Zoom lens, 17 elements, 56.5 to 194.01 mm, f/3.78 to 6.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d23, d29
    1: (3.86, 15.12, 4.09, 10.025977),
    2: (23.48, 3.64, 5.48, 23.737952),
    3: (32.68, 1.27, 1.5, 44.188517),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, -3.16609e-05, 3.39904e-07, 4.7386e-09, -4.98257e-11),
    18: (0.0, 5.67745e-05, 6.21973e-07, 6.27275e-09, -4.26978e-11),
}  # fmt: skip


def rows(d5, d10, d23, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (68.382, 3.1, 1.48749),  # 1
        (184.452, 0.2, None),
        (87.017, 1.5, 1.72047),
        (43.783, 5.3, 1.48749),
        (-207.658, d5, None),  # 5
        (-92.7, 0.9, 1.6935),
        (20.215, 2.8, 1.80809),
        (51.908, 1.99, None),
        (-41.117, 0.9, 1.804),
        (1367.687, d10, None),  # 10
        (20.229, 4.37, 1.57099),
        (-222.747, 0.5, None),
        (16.872, 4.52, 1.497),
        (-306.488, 0.9, 1.84666),
        (27.205, 2.81, None),  # 15
        (0.0, 2.53, None),
        (54.427, 2.0, 1.58313),
        (160.134, 1.5, None),
        (-138.752, 1.82, 1.8061),
        (-25.017, 0.8, 1.6968),  # 20
        (30.284, 1.82, None),
        (19.262, 4.16, 1.48749),
        (-45.399, d23, None),
        (186.197, 0.6, 1.6968),
        (13.287, 2.0, 1.54072),  # 25
        (39.121, 19.1, None),
        (-32.141, 3.3, 1.8061),
        (-18.391, 1.0, 1.48749),
        (279.85, d29, None),  # 29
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
print(json.dumps(out))
