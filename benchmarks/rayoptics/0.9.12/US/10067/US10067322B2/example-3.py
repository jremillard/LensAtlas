"""Camera lens, 11 elements, 34.4 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d13, d21
    1: (5.66, 8.15, 39.05),
    2: (5.08, 7.99, 39.79),
    3: (4.61, 7.84, 40.41),
    4: (3.37, 7.32, 42.17),
    5: (1.36, 6.05, 45.45),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -3.19409e-06, -2.62532e-09, -3.27178e-12, 6.19827e-15, -7.76719e-18),
    20: (0.0, -6.897e-06, -6.69346e-10, -5.1536e-12, 2.55311e-15, 0.0),
}  # fmt: skip


def rows(d8, d13, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (-700.505, 2.62, 1.69895),  # 1
        (32.576, 8.34, None),
        (136.865, 3.56, 2.001),
        (-1317.089, 0.26, None),
        (145.725, 3.43, 1.58313),  # 5
        (45.072, 8.39, None),
        (81.709, 5.43, 1.91082),
        (-240.566, d8, None),
        (43.026, 5.48, 1.91082),
        (7621.861, 4.55, None),  # 10
        (95.284, 2.96, 1.59522),
        (-244.543, 1.53, 1.74077),
        (33.283, d13, None),
        (0.0, 7.67, None),
        (-19.692, 1.64, 1.84666),  # 15
        (-652.845, 4.03, 1.881),
        (-47.159, 1.34, None),
        (106.269, 7.23, 1.59522),
        (-33.447, 0.15, None),
        (-135.606, 3.98, 1.854),  # 20
        (-43.58, d21, None),  # 21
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
print(json.dumps(out))
