"""Zoom projection lens, 25 elements, -5.434 to --5.434 to -5.8279 mm, f/-1.99441 to -1.99434, f/-1.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 39
DISTANCE = 1080.0  # of the object

POSITIONS = {  # entrance pupil diameter, d30, d36, d45, d51, d53
    1: (2.72462, 97.891, 2.0, 3.0055, 16.368, 1.717801),
    2: (2.81412, 92.278, 7.6127, 2.588, 16.7855, 1.726358),
    3: (2.92222, 85.417, 14.4741, 2.0014, 17.3722, 1.736705),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, 1.03066e-06, -8.06153e-08, 1.02233e-10, -2.00539e-13, 1.58927e-16),
    8: (-0.826364, -7.6922e-06, -1.08964e-07, -1.82713e-10, 4.91059e-13, 8.04265e-16),
    17: (0.0, 1.6844e-07, 1.39674e-08, -2.18164e-10, 8.2437e-13, -8.23451e-16),
    18: (0.0, 1.01581e-05, 1.23765e-08, 7.65915e-11, -3.83513e-13, 1.00766e-15),
}  # fmt: skip


def rows(d30, d36, d45, d51, d53):
    """Surfaces 1 to 53: radius (0 is flat), thickness, index."""
    return [
        (80.595, 4.5, 1.84666),  # 1
        (44.273, 11.4466, None),
        (72.0484, 7.974, 1.85883),
        (136.7217, 0.2, None),
        (49.6491, 2.5, 1.87071),  # 5
        (24.0061, 5.8329, None),
        (24.0005, 2.6, 1.5856),
        (12.348, 12.677, None),
        (93.1304, 3.4642, 1.5168),
        (-200.0022, 6.2754, None),  # 10
        (-374.2816, 3.0593, 1.61997),
        (-43.9722, 1.0407, None),
        (136.6827, 8.0221, 1.437),
        (-22.4137, 1.7869, None),
        (-27.1946, 1.5, 1.86966),  # 15
        (293.6769, 4.2142, None),
        (-44.5789, 7.0318, 1.80755),
        (-21.5812, 2.234, None),
        (526.6491, 13.3109, 1.497),
        (-44.4434, 10.0757, None),  # 20
        (110.8485, 8.4496, 1.92286),
        (-685.0357, 0.2, None),
        (39.0249, 13.4448, 1.92286),
        (88.9043, 14.901, None),
        (-538.9016, 5.0, 1.80809),  # 25
        (38.7642, 10.7733, None),
        (-40.6253, 9.9655, 1.77047),
        (129.9372, 20.351, None),
        (-130.8187, 12.0575, 1.85451),
        (-44.698, d30, None),  # 30
        (189.9017, 6.0948, 1.7725),
        (-189.9017, 45.498, None),
        (-58.7808, 1.5, 1.5927),
        (58.7808, 3.0838, None),
        (68.8857, 8.3058, 1.497),  # 35
        (-47.6968, d36, None),
        (30.0113, 6.0722, 1.673),
        (75.0369, 1.8869, None),
        (0.0, 0.2, None),
        (38.5539, 1.5, 1.5168),  # 40
        (19.4461, 28.347, None),
        (-24.9145, 1.5, 1.738),
        (-246.2255, 1.2295, None),
        (327.4814, 8.218, 1.437),
        (-29.0079, d45, None),  # 45
        (68.9984, 7.9096, 1.497),
        (-68.9984, 0.7833, None),
        (62.9375, 1.8, 1.738),
        (31.8084, 3.2238, None),
        (37.3571, 10.0938, 1.437),  # 50
        (-80.6014, d51, None),
        (0.0, 31.9, 1.5168),
        (0.0, d53, None),  # 53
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
lens = build(table, epd=epd, distance=DISTANCE)
out["bf_1"] = focus(lens)
lens = build(table, epd=epd, angle=67.253)
out["ih_1"] = chief_ray_height(lens)
epd, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_2"] = focal_length(lens)
lens = build(table, epd=epd, distance=DISTANCE)
out["bf_2"] = focus(lens)
epd, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_3"] = focal_length(lens)
lens = build(table, epd=epd, distance=DISTANCE)
out["bf_3"] = focus(lens)
print(json.dumps(out))
