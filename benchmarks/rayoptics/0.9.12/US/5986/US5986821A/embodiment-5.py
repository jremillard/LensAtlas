"""Zoom lens, 7 elements, 29 to 77.5 mm, f/4.17 to 11.14. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d15
    1: (10.9868, 8.1519),
    2: (2.1856, 54.4143),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.08526521, -4.176057886565e-05, 3.222316115856e-07, -5.990036891049e-09, 2.499524715945e-11),
}  # fmt: skip


def rows(d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (11.897, 1.45, 1.67369),  # 1
        (19.28079, 1.1186, None),
        (-16.24711, 2.75, 1.835),
        (8.65286, 0.0248, None),
        (8.65286, 3.2, 1.497),  # 5
        (-14.82913, 1.9, None),
        (25.29299, 3.2, 1.56772),
        (-13.63071, 0.8, None),
        (0.0, d9, None),
        (-57.11338, 2.75, 1.78278),  # 10
        (-15.84022, 1.9238, None),
        (-11.72657, 0.8, 1.85),
        (-25.74903, 1.3969, None),
        (-14.46646, 0.8, 1.835),
        (-156.19748, d15, None),  # 15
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
