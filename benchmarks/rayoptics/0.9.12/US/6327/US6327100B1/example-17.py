"""Zoom lens, 8 elements, 38.368 to 102.5 mm, f/4.11 to 8.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d10, d16
    1: (2.0, 0.73252, 7.7642, 7.06793),
    2: (7.90736, 0.37, 3.07868, 26.485546),
    3: (10.30299, 0.7, 1.1, 44.691012),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -5.5218e-06, -1.043e-07, 1.5627e-09, -1.1766e-11),
    10: (0.0, 0.00012323, -4.6225e-08, 1.2523e-08, -3.524e-10),
    11: (0.0, 3.1603e-05, -1.2912e-07, 1.2697e-08, -3.6932e-10),
    15: (0.0, 5.8265e-05, 3.6115e-07, -2.0809e-09, 3.7992e-11),
}  # fmt: skip


def rows(d4, d7, d10, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (11.5582, 2.75, 1.48749),  # 1
        (122.2804, 0.1, None),
        (115.5311, 1.0, 1.8044),
        (29.4402, d4, None),
        (-17.5941, 0.8015, 1.48749),  # 5
        (-63.5759, 0.8436, None),
        (0.0, d7, None),
        (16.2511, 3.6484, 1.84666),
        (9.1743, 4.2921, 1.57099),
        (-17.3932, d10, None),  # 10
        (-11.8105, 1.1, 1.7725),
        (1282.9495, 1.0777, None),
        (-56.9184, 3.62, 1.84666),
        (-16.7949, 0.77, None),
        (-12.6636, 1.5, 1.788),  # 15
        (-31.2231, d16, None),  # 16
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
