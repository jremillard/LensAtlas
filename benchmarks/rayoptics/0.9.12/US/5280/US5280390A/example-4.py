"""Zoom lens, 9 elements, 25.87 to 48.7 mm, f/3.9 to 7.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d17
    1: (8.786, 8.837742),
    2: (1.97, 37.085507),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -3.2349485e-05, 7.1985252e-08, -3.1742409e-09),
    11: (0.0, 8.5463783e-05, 1.2715046e-06, -1.7976101e-08),
}  # fmt: skip


def rows(d11, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (161.33, 1.4, 1.834),  # 1
        (11.508, 3.62, None),
        (-104.61, 1.947, 1.49176),
        (-100.813, 0.15, None),
        (14.399, 3.16, 1.71736),  # 5
        (98.949, 5.048, None),
        (20.087, 3.771, 1.48749),
        (-9.398, 1.37, 1.84666),
        (-15.717, 2.092, None),
        (-25.783, 1.4, 1.49176),  # 10
        (-17.398, d11, None),
        (-19.188, 2.536, 1.80518),
        (-13.125, 2.85, None),
        (-11.99, 1.35, 1.834),
        (-18.46, 1.784, None),  # 15
        (-12.579, 1.4, 1.834),
        (-41.56, d17, None),  # 17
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
