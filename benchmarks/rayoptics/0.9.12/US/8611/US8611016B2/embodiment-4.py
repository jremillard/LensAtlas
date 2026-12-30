"""Zoom lens, 17 elements, 18.5399 to 174.5984 mm, f/3.60533 to 5.76838. RayOptics 0.9.12.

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
    1: (5.14236, 1.987, 38.9682, 1.5, 3.1, 28.5066, 16.244081),
    2: (11.5095, 21.0846, 12.2305, 9.1399, 17.1421, 14.4644, 16.244046),
    3: (30.2682, 39.9552, 1.0, 1.5, 16.1241, 15.4825, 16.239554),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    6: (0.0, 2.18078e-05, -3.1317e-08, -6.88758e-10, 4.10811e-12, 1.05938e-24, -2.47656e-28),
    13: (0.0, -1.01072e-05, 6.12657e-09, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, 1.0911e-05, 1.19433e-08, 0.0, 0.0, 0.0, 0.0),
    19: (0.0, -1.02373e-05, 2.38152e-08, -5.10196e-10, 6.20653e-12, 0.0, 0.0),
    27: (0.0, 4.15374e-05, 2.80506e-08, 0.0, 0.0, 0.0, 0.0),
    28: (0.0, 1.67525e-05, 1.54487e-07, 0.0, 0.0, 0.0, 0.0),
    29: (0.0, 3.95211e-06, -4.51318e-09, 0.0, 0.0, 0.0, 0.0),
    30: (0.0, 2.86326e-05, -4.15745e-08, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d12, d17, d21, d28, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (80.6673, 1.5, 1.84666),  # 1
        (51.5703, 8.083, 1.497),
        (-254.9346, 0.15, None),
        (46.4096, 4.7384, 1.618),
        (147.9449, d5, None),  # 5
        (-61.7406, 0.1659, 1.5134),
        (-67.2354, 1.05, 1.883),
        (15.0838, 3.7904, None),
        (-28.2055, 0.8, 1.72916),
        (52.8949, 0.15, None),  # 10
        (31.9153, 2.2378, 1.94595),
        (-283.7147, d12, None),
        (17.0228, 4.1305, 1.68893),
        (-191.7447, 1.6203, None),
        (93.5108, 0.8, 1.85014),  # 15
        (11.5939, 4.4282, 1.497),
        (-197.2418, d17, None),
        (0.0, 3.5, None),
        (30.5018, 3.3249, 1.55332),
        (-22.2206, 0.6, 1.80518),  # 20
        (-35.7434, d21, None),
        (20.9432, 0.6, 1.83481),
        (11.5022, 2.3805, None),
        (-17.4817, 0.6, 1.8042),
        (67.9406, 2.0703, 1.78472),  # 25
        (-61.0368, 0.15, None),
        (32.8552, 2.7436, 1.5311),
        (-60.7464, d28, None),
        (20.2602, 4.6481, 1.5067),
        (85.3546, d30, None),  # 30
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
lens = build(table, epd=epd, angle=33.4659)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
lens = build(table, epd=epd, angle=10.7418)
out["ih_2"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
lens = build(table, epd=epd, angle=3.4958)
out["ih_3"] = chief_ray_height(lens)
print(json.dumps(out))
