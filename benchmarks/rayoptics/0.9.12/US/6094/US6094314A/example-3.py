"""Zoom lens, 2 elements, 4.55 to 10 mm, f/2.8 to 3.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.23  # no value depends on it

POSITIONS = {  # d2, d5, d8
    1: (46.4554, 6.309, 9.69),
    2: (25.1017, 8.124, 9.69),
    3: (13.2045, 10.347, 9.69),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.07941287, -8.808001e-08, -5.903164e-07, 3.804484e-09, -1.591253e-11),
    4: (17.11194, -0.001193943, -2.782196e-05, -1.155262e-06, -7.857594e-08),
    6: (62.45612, -1.736043e-08, -3.905838e-09, 2.548671e-10, 0.0),
}  # fmt: skip


def rows(d2, d5, d8):
    """Surfaces 1 to 8: radius (0 is flat), thickness, index."""
    return [
        (172.632162, 2.230566, 1.664459),  # 1
        (13.639534, d2, None),
        (0.0, 1.660682, None),
        (-30.89272, 6.409483, 1.49241),
        (-6.140606, d5, None),  # 5
        (78481.837471, 0.0, 1001.0),
        (0.0, 1.5, 1.49241),
        (0.0, d8, None),  # 8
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
