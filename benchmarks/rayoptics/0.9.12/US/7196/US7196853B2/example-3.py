"""Zoom lens, 18 elements, 17.5 to 82.42 mm, f/3.6 to 5.33. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.87  # no value depends on it

POSITIONS = {  # d5, d14, d18, d21, d26, d32
    1: (2.3, 16.63, 1.26, 0.95, 9.74, 35.602621),
    2: (17.08, 7.65, 1.78, 4.86, 5.3, 41.55783),
    3: (30.08, 1.02, 1.91, 7.24, 2.79, 47.939626),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-1.9605, 1.6239e-06, -5.85504e-08, 3.35453e-10, -6.60788e-13),
    28: (-0.00114685, 4.41597e-06, 7.68703e-09, 2.06119e-12, 2.40854e-13),
}  # fmt: skip


def rows(d5, d14, d18, d21, d26, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (104.472, 1.8, 1.84666),  # 1
        (44.66, 6.9, 1.772499),
        (326.415, 0.12, None),
        (47.86, 4.6, 1.733997),
        (142.923, d5, None),  # 5
        (70.21, 0.05, 1.52421),
        (75.152, 1.2, 1.772499),
        (10.804, 5.83, None),
        (-55.33, 1.0, 1.834807),
        (34.736, 0.13, None),  # 10
        (17.972, 5.0, 1.740769),
        (-29.277, 0.25, None),
        (-25.299, 1.0, 1.696797),
        (54.622, d14, None),
        (0.0, 1.5, None),  # 15
        (34.064, 0.9, 1.834807),
        (13.35, 3.4, 1.48749),
        (-40.663, d18, None),
        (23.587, 3.8, 1.48749),
        (-16.337, 1.0, 1.84666),  # 20
        (-20.944, d21, None),
        (-47.291, 2.0, 1.84666),
        (-17.174, 0.8, 1.72342),
        (442.332, 3.62, None),
        (-28.511, 1.0, 1.58913),  # 25
        (56.357, d26, None),
        (126.327, 6.0, 1.583126),
        (-25.957, 0.15, None),
        (76.9, 7.5, 1.496999),
        (-23.481, 1.67, None),  # 30
        (-21.73, 1.5, 1.84666),
        (-46.529, d32, None),  # 32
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
