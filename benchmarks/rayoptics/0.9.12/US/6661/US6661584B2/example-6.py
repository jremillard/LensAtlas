"""Zoom lens, 11 elements, 36 to 150 mm, f/4.6 to 11.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d16, d22
    1: (0.54, 13.27, 7.35238),
    2: (5.12, 7.88, 22.295925),
    3: (13.39, 0.91, 77.434809),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, 1.68502e-05, 1.90134e-07, -2.70365e-09, 1.91024e-11),
}  # fmt: skip


def rows(d4, d16, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (-21.392, 0.9, 1.84666),  # 1
        (-30.521, 0.12, None),
        (37.279, 2.7, 1.51633),
        (-34.218, d4, None),
        (-27.759, 1.0, 1.772499),  # 5
        (84.016, 0.91, None),
        (244.663, 1.68, 1.805181),
        (-27.145, 0.5, None),
        (0.0, 4.7, None),
        (-12.534, 0.8, 1.834),  # 10
        (-24.703, 1.43, None),
        (-56.2, 2.91, 1.48749),
        (-16.804, 0.22, None),
        (44.864, 0.9, 1.84666),
        (21.162, 3.8, 1.583126),  # 15
        (-20.758, d16, None),
        (-41.439, 2.8, 1.84666),
        (-19.755, 0.51, None),
        (-21.703, 1.3, 1.772499),
        (878.446, 3.71, None),  # 20
        (-20.367, 1.45, 1.772499),
        (-229.101, d22, None),  # 22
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
