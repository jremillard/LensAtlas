"""Zoom lens, 20 elements, 28.858 to 72.7337 mm, f/2.9232 to 2.923. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d21, d32
    1: (3.4612, 12.8313, 6.6361, 35.7783),
    2: (15.4239, 6.2213, 2.6888, 45.4571),
    3: (32.074, 0.5029, 0.5, 57.6298),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 1.14541e-05, -5.91316e-09, 4.63776e-11, -1.69037e-13, 5.02394e-16),
    14: (0.0, -4.10185e-06, -1.71684e-08, 3.67008e-11, -1.96302e-13, 0.0),
    30: (0.0, -1.94448e-05, -1.78252e-08, -3.07457e-12, -2.25995e-13, 0.0),
}  # fmt: skip


def rows(d5, d14, d21, d32):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (206.2595, 0.8, 1.92286),  # 1
        (105.4764, 4.6224, 1.618),
        (552.1674, 0.2, None),
        (52.6136, 5.7381, 1.6968),
        (123.9069, d5, None),  # 5
        (115.8365, 0.3, 1.5146),
        (72.7788, 1.0, 1.72916),
        (16.8434, 6.5483, None),
        (-45.9097, 0.8, 1.60562),
        (21.6571, 5.5636, 1.76182),  # 10
        (-92.3621, 5.8395, None),
        (-17.862, 0.8, 1.6968),
        (-28.0227, 0.2, 1.5146),
        (-28.0227, d14, None),
        (0.0, 1.0, None),  # 15
        (53.2381, 0.8, 1.92286),
        (35.2262, 10.7982, 1.497),
        (-19.6892, 0.8, 1.8042),
        (-50.6521, 0.6915, None),
        (198.3532, 2.6654, 1.92286),  # 20
        (-165.9439, d21, None),
        (40.1555, 8.404, 1.59349),
        (-55.9229, 0.2, None),
        (-112.4693, 5.1793, 1.497),
        (-31.9203, 0.8, 1.90366),  # 25
        (-62.3177, 0.2, None),
        (30.8262, 2.1737, 1.8042),
        (16.5692, 5.8698, 1.497),
        (35.1367, 5.0995, None),
        (-216.6732, 0.2, 1.5146),  # 30
        (-99.7187, 1.0, 1.48749),
        (-2145.4491, d32, None),
        (0.0, 2.0, 1.5168),
        (0.0, 1.0, None),  # 34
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
