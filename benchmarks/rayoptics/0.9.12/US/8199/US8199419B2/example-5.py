"""Projection lens with variable focal length, 8 elements, 1 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.05  # no value depends on it

POSITIONS = {  # d3, d8, d14, d18
    1: (1.946, 0.13, 0.072, 0.00143359),
    2: (1.484, 0.273, 0.392, 0.0005701099),
    3: (1.946, 0.118, 0.085, 0.0007680383),
    4: (1.484, 0.255, 0.409, 0.0006968694),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    3: (0.0, 0.016976, -0.16264, 0.090641, 0.27356, -0.95014, 0.035903, 1.6281, -1.3184),
}  # fmt: skip


def rows(d3, d8, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (3.89, 0.087, 1.6516),  # 1
        (1.056, 0.008, 1.5277),
        (0.949, d3, None),
        (2.222, 0.202, 1.804),
        (-11.045, 0.353, None),  # 5
        (0.0, 1.166, None),
        (30.918, 0.115, 1.7725),
        (-2.643, d8, None),
        (-0.9, 0.054, 1.8467),
        (6.279, 0.08, None),  # 10
        (-1.347, 0.314, 1.713),
        (-1.169, 0.011, None),
        (14.03, 0.323, 1.497),
        (-1.198, d14, None),
        (2.075, 0.249, 1.7725),  # 15
        (1417.836, 0.679, None),
        (0.0, 1.206, 1.5163),
        (0.0, d18, None),  # 18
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
