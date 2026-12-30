"""Zoom lens, 18 elements, 14.56 to 240.0006 mm, f/3.64034 to 6.55286. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # entrance pupil diameter, d5, d13, d28, d30, d32, d34
    1: (3.99963, 0.45, 32.0705, 1.6, 7.4357, 0.45, 20.744294),
    2: (10.3335, 33.128, 8.0673, 6.0535, 7.5517, 14.1292, 20.745107),
    3: (36.6253, 64.5054, 1.0, 1.5864, 14.2107, 30.8358, 20.740951),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, 5.1278e-05, 9.0744e-08, -4.56669e-10, 5.08991e-12),
    24: (0.0, -1.64653e-05, 0.0, 0.0, 0.0),
    30: (0.0, -1.95053e-05, -7.39585e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d28, d30, d32, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (95.9663, 1.8, 1.68893),  # 1
        (56.8754, 6.8481, 1.497),
        (-523.5719, 0.2, None),
        (64.0726, 3.6823, 1.497),
        (192.7406, d5, None),  # 5
        (45.1642, 1.0, 1.883),
        (14.3603, 6.9273, None),
        (-44.6447, 0.7, 1.83481),
        (53.9641, 0.2, None),
        (29.6167, 3.1593, 1.94595),  # 10
        (-140.8978, 2.8335, None),
        (-20.5943, 0.7, 1.8042),
        (-58.344, d13, None),
        (0.0, 1.5, None),
        (16.6169, 1.4024, 1.92286),  # 15
        (22.0545, 1.006, None),
        (84.8402, 0.8, 1.772),
        (52.8134, 0.2, None),
        (18.3057, 3.6506, 1.48749),
        (-35.7784, 0.2, None),  # 20
        (61.4194, 0.6, 1.76182),
        (11.3498, 2.305, 1.48749),
        (21.659, 1.413, None),
        (28.6895, 3.9798, 1.525),
        (-16.361, 0.6, 1.54814),  # 25
        (-50.9029, 1.4314, None),
        (71.4813, 2.2166, 1.51742),
        (-27.2019, d28, None),
        (81.9476, 0.7, 1.525),
        (14.3074, d30, None),  # 30
        (-14.0921, 0.7, 1.59282),
        (-20.5458, d32, None),
        (-35.1071, 1.3627, 1.92286),
        (-26.3052, d34, None),  # 34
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
lens = build(table, epd=epd, angle=39.6355)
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
