"""Zoom lens, 7 elements, 6.45208 to 25.49743 mm, f/2.9708 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8

POSITIONS = {  # entrance pupil diameter, d2, d7, d12, d14
    1: (2.17183, 0.31924, 9.45827, 2.77791, 4.0344),
    2: (2.99406, 2.25737, 5.3613, 9.11561, 2.78209),
    3: (4.55311, 5.02792, 1.34833, 15.30831, 3.39431),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.239, -7.2413e-06, -4.0959e-06, 6.126e-11, -2.3019e-09),
    2: (4.6801, 8.0872e-05, -3.3793e-06, -1.8316e-07, 2.9694e-09),
    3: (1.9022, -0.00060586, 6.1661e-05, -2.1406e-06, 2.6928e-08),
    4: (-0.0906, -0.00065916, 5.0762e-05, 2.5205e-06, -1.1728e-07),
    5: (0.0, 0.00032402, 8.4797e-06, 0.0, 0.0),
    6: (0.0, -0.0006, 0.0, 0.0, 0.0),
    7: (7.1865, -0.00016, 0.0, 0.0, 0.0),
    9: (-3.0231, 0.0036716, -0.00013025, 1.2545e-05, -3.0304e-07),
    10: (-1.4301, 0.00085325, 2.7829e-05, 4.3372e-06, 0.0),
    13: (9.6449, -0.00033648, 2.1031e-05, -8.7568e-07, 1.2082e-08),
}  # fmt: skip


def rows(d2, d7, d12, d14):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (16.7505, 2.3212, 1.497),  # 1
        (-34.9627, d2, None),
        (-22.8401, 0.7, 1.52542),
        (6.4242, 1.874, None),
        (-21.1421, 0.8, 1.58313),  # 5
        (17.8005, 0.6046, 1.63494),
        (131.5083, d7, None),
        (0.0, -0.1, None),
        (4.3682, 1.8843, 1.7432),
        (-63.9755, 0.1, None),  # 10
        (5.7772, 1.1, 1.92286),
        (2.94, d12, None),
        (-166.6984, 2.3259, 1.52542),
        (-8.1475, d14, None),
        (0.0, 1.0, 1.51633),  # 15
        (0.0, 1.0793, None),  # 16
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
lens = build(table, epd=epd, angle=34.1)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
