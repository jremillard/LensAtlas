"""Zoom lens, embodiment 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14
    1: (8.564, 8.496),
    2: (2.2, 48.4235),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (1.0562578615, 3.758393429605e-05, -2.378316850648e-08, 7.140053369628e-09, -6.619121795638e-11),
}  # fmt: skip


def rows(d8, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (13.491, 1.57, 1.51742),  # 1
        (52.178, 0.82, None),
        (-14.86, 4.62, 1.835),
        (14.86, 2.85, 1.51823),
        (-12.678, 0.58, None),  # 5
        (21.477, 2.78, 1.48749),
        (-21.477, 1.25, None),
        (0.0, d8, None),
        (-32.044, 2.06, 1.80518),
        (-14.798, 2.06, None),  # 10
        (-11.489, 0.95, 1.834),
        (-76.957, 3.51, None),
        (-10.253, 1.01, 1.5168),
        (-21.953, d14, None),  # 14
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
