"""Zoom lens, 10 elements, 1 to 2.366 mm, f/3.61 to 5.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d18, d19
    1: (1.70279, -0.00945, 1.97795),
    2: (0.52436, 0.28182, 2.51888),
    3: (0.06061, 0.55307, 3.02242),
}

ASPHERES = {  # surface: K, A4
    3: (-0.8043, 0.16357),
}  # fmt: skip


def rows(d7, d18, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (3.3998, 0.1037, 1.80218),  # 1
        (1.2196, 0.0018, 1.50625),
        (0.9551, 0.7632, None),
        (-139.4779, 0.0976, 1.796681),
        (1.3282, 0.26, None),  # 5
        (1.8337, 0.2744, 1.7552),
        (-153.7854, d7, None),
        (3.9286, 0.1403, 1.5168),
        (-5.683, 0.0061, None),
        (1.0989, 0.1646, 1.51823),  # 10
        (3.8558, 0.122, None),
        (0.0, 0.0305, None),
        (1.2621, 0.3997, 1.51823),
        (-1.3576, 0.122, 1.834),
        (0.9562, 0.061, None),  # 15
        (2.0528, 0.061, 1.834),
        (0.9714, 0.3049, 1.5168),
        (-1.1079, d18, None),
        (0.0, d19, None),  # 19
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
