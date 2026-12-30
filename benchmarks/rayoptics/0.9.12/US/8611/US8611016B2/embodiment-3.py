"""Zoom lens, 17 elements, 17.51 to 164.9003 mm, f/3.60518 to 5.76897. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # entrance pupil diameter, d5, d12, d17, d21, d28, d30
    1: (4.8569, 1.895, 38.9163, 1.5, 3.1, 27.829, 15.972133),
    2: (10.87, 21.0124, 12.8343, 8.4646, 16.7748, 14.1542, 15.972178),
    3: (28.584, 39.8115, 1.0, 1.5, 18.8282, 12.1008, 15.968946),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    6: (0.0, 1.93253e-05, -3.16908e-08, -6.40929e-10, 3.54689e-12, 2.66112e-24, -2.02843e-28),
    13: (0.0, -9.80366e-06, 1.05306e-08, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, 1.02788e-05, 1.48632e-08, 0.0, 0.0, 0.0, 0.0),
    19: (0.0, -8.80224e-06, 3.58312e-08, -8.16452e-10, 1.02445e-11, 0.0, 0.0),
    27: (0.0, 4.18434e-05, 1.14558e-08, 0.0, 0.0, 0.0, 0.0),
    28: (0.0, 1.29529e-05, 1.47395e-07, 0.0, 0.0, 0.0, 0.0),
    29: (0.0, 9.80214e-06, -1.0095e-08, 0.0, 0.0, 0.0, 0.0),
    30: (0.0, 3.88774e-05, -6.79912e-08, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d12, d17, d21, d28, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (78.8774, 1.5, 1.84666),  # 1
        (51.1199, 8.2057, 1.497),
        (-309.8405, 0.15, None),
        (46.9303, 4.8727, 1.618),
        (153.2666, d5, None),  # 5
        (-78.1668, 0.3, 1.5134),
        (-69.056, 1.05, 1.883),
        (14.6086, 4.087, None),
        (-26.2586, 0.8, 1.72916),
        (54.9667, 0.15, None),  # 10
        (32.5754, 2.2909, 1.94595),
        (-229.6823, d12, None),
        (17.1027, 3.8662, 1.68893),
        (-252.1369, 1.8355, None),
        (78.9486, 0.8, 1.85014),  # 15
        (11.5076, 4.2801, 1.497),
        (-128.6616, d17, None),
        (0.0, 3.5, None),
        (31.4057, 3.0985, 1.55332),
        (-22.9945, 0.6, 1.80518),  # 20
        (-38.0884, d21, None),
        (23.5604, 0.6, 1.83481),
        (12.0238, 2.6467, None),
        (-15.5011, 0.6, 1.8042),
        (309.5236, 2.1093, 1.78472),  # 25
        (-40.5984, 0.15, None),
        (40.4163, 3.0154, 1.5311),
        (-46.2137, d28, None),
        (21.4448, 4.8483, 1.5067),
        (186.7431, d30, None),  # 30
    ]


def build(table, epd=1.0, angle=0.0, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle or 1.0, flds=[0.0, angle or 1.0])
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


def chief_ray_height(opm):
    """Height at the image, not a number if the ray is lost or misses the center of the stop."""
    fld = opm["optical_spec"]["fov"].fields[1]
    try:
        fld.aim_info = trace.aim_chief_ray(opm, fld, WAVELENGTH)
        ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, WAVELENGTH)
    except TraceError:
        return math.nan
    pupil = abs(opm["analysis_results"]["parax_data"].fod.enp_radius)
    aimed = abs(float(ray[STOP][0][1])) < 1e-3 * pupil
    return abs(float(ray[-1][0][1])) if aimed else math.nan


out = {}
epd, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=35.0198)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=11.2522)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=3.684)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
