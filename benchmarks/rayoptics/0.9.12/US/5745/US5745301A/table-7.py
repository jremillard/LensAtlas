"""Small zoom lens for an electronic camera, 2.75-5.5 mm, F/1.7-2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 4
EPD = 0.14  # no value depends on it

POSITIONS = {  # d2, d5, d8
    1: (5.053, 0.323, 1.40448),
    2: (0.45, 4.926, 1.40448),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -0.0012527, -7.9555e-07, 1.4713e-06, 5.5037e-08, 1.5157e-09, -9.3093e-12),
    2: (0.0, -0.012812, -8.166e-05, -0.00028414, -1.1018e-05, 1.6584e-05, 6.292e-06),
    3: (0.0, -0.0069214, -0.011828, -0.0026848, 0.00132, 0.00084427, -0.00028703),
    5: (0.0, 0.0058279, -0.0051619, -0.00055055, 0.00073209, 0.00023819, -0.00011639),
    6: (0.0, -0.0021316, 0.00061825, 9.9131e-07, -4.882e-06, -1.5303e-06, 2.2678e-07),
    8: (0.0, 0.029516, -0.0016791, -0.00019826, 3.9826e-05, 2.034e-05, -2.2356e-06),
}  # fmt: skip


def rows(d2, d5, d8):
    """Surfaces 1 to 8: radius (0 is flat), thickness, index."""
    return [
        (6.2798, 3.81301, 1.49354),  # 1
        (2.3184, d2, None),
        (-8.6346, 1.14, 1.48914),
        (0.0, 1.14707, 1.48914),
        (-2.5287, d5, None),  # 5
        (4.4628, 1.42354, 1.65222),
        (2.3232, 3.769, 1.48914),
        (-2.4592, d8, None),  # 8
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
