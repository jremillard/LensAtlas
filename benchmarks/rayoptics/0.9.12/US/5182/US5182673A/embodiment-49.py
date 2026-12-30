"""Zoom lens, 9 elements, 36.001 to 102.002 mm, f/2.61 to 5.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12, d18
    1: (27.281, 13.355, 7.073521),
    2: (10.119, 13.355, 17.50839),
    3: (0.8, 13.355, 33.56599),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.84142, -1.14474e-05, -7.67207e-08, -2.37502e-10, 2.53178e-13),
    17: (-0.553246, -6.53456e-06, 8.00576e-09, -2.75367e-10, 4.4135e-13),
}  # fmt: skip


def rows(d4, d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-79.579, 1.0, 1.835),  # 1
        (36.942, 2.235, None),
        (41.644, 4.062, 1.84666),
        (178.771, d4, None),
        (18.505, 8.169, 1.56873),  # 5
        (-3634.191, 0.801, None),
        (21.171, 3.948, 1.51728),
        (-298.584, 0.613, None),
        (-72.611, 1.764, 1.878),
        (13.173, 7.16, 1.48749),  # 10
        (-31.964, 1.0, None),
        (0.0, d12, None),
        (-36.43, 3.51, 1.84666),
        (-17.118, 1.4, None),
        (-16.109, 1.0, 1.755),  # 15
        (-43.667, 4.701, None),
        (-14.418, 1.0, 1.755),
        (-35.916, d18, None),  # 18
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
