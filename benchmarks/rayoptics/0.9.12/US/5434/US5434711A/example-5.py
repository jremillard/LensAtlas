"""Zoom lens, 4 elements, 39.18 to 102 mm, f/4 to 8.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6, d8
    1: (4.02, 13.85, 12.867893),
    2: (10.25, 7.6, 35.022644),
    3: (13.16, 4.69, 57.482868),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -1.37615e-06, -5.77215e-08, 1.00246e-09),
    2: (0.0, 1.06053e-05, -8.82891e-08, 1.51502e-09),
    5: (0.0, -0.000264782, -2.2831e-06, -2.0533e-08),
    6: (0.0, -9.85591e-06, 1.40264e-07, 1.13491e-08),
    7: (0.0, 8.35198e-05, 8.6179e-07, -6.86891e-09),
    8: (0.0, 2.1277e-05, -5.59959e-08, -7.65894e-10),
}  # fmt: skip


def rows(d4, d6, d8):
    """Surfaces 1 to 8: radius (0 is flat), thickness, index."""
    return [
        (-85.249, 1.5, 1.58547),  # 1
        (83.053, 0.75, None),
        (15.237, 4.62, 1.48749),
        (-2524.754, d4, None),
        (-16.153, 6.4, 1.56907),  # 5
        (-9.702, d6, None),
        (-11.909, 1.5, 1.72916),
        (-55.343, d8, None),  # 8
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
