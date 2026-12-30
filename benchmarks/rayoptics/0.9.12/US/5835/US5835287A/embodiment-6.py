"""Zoom lens, 4 elements, 31.875 to 48.75 mm, f/7.8 to 9.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d5, d6, d10
    1: (13.866, 1.25, 13.407, 31.107),
    2: (6.282, 8.834, 6.406, 37.919),
    3: (2.235, 12.881, 0.625, 43.513),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -9.25747e-06, -1.69397e-07, 1.84503e-09, -6.20878e-12),
    9: (0.0, -9.10285e-05, 4.0226e-07, -1.2331e-08, 8.83985e-11),
}  # fmt: skip


def rows(d3, d5, d6, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (124.839, 1.5, 1.65844),  # 1
        (20.8333, 7.5, None),
        (0.0, d3, None),
        (17.259, 2.5, 1.49108),
        (75.0479, d5, None),  # 5
        (0.0, d6, None),
        (17.4813, 3.214, 1.48749),
        (-105.3704, 5.281, None),
        (-73.0714, 1.625, 1.58518),
        (41.5076, d10, None),  # 10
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
