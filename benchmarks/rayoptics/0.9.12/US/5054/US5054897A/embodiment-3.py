"""Video lens, 8 elements, 8.5 to 19 mm, f/2 to 2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.43  # no value depends on it

POSITIONS = {  # d6, d15, d17
    1: (20.565, 7.919, 0.9964767),
    2: (9.31, 11.51, 0.9973723),
    3: (1.783, 16.878, 0.9989616),
}

ASPHERES = {  # surface: K, A4, A6
    3: (-8.2036, 7.1475e-06, 3.0085e-09),
    6: (290.833, 1.507e-06, -2.888e-07),
    11: (0.19656, 6.9726e-06, -1.0028e-07),
    12: (0.25215, -8.6296e-07, 1.1354e-07),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (15.804, 1.2, 1.834),  # 1
        (7.516, 2.36, None),
        (-28.101, 1.7, 1.49154),
        (14.729, 0.88, None),
        (14.479, 2.5, 1.585),  # 5
        (-117.124, d6, None),
        (0.0, 1.5, None),
        (46.328, 2.1, 1.62041),
        (-30.848, 0.2, None),
        (8.912, 5.1, 1.49154),  # 10
        (-25.95, 0.45, None),
        (-17.645, 3.14, 1.585),
        (6.927, 1.67, None),
        (13.147, 2.7, 1.51823),
        (-18.399, d15, None),  # 15
        (0.0, 5.0, 1.5168),
        (0.0, d17, None),  # 17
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
