"""Zoom projection lens, 25 elements, -5.437 to --5.4373 to -5.832 mm, f/-1.9946 to -1.99524, f/-1.99 to -2. RayOptics 0.9.12.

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
    1: (2.72601, 98.897, 2.0, 3.1395, 16.2211, 1.720567),
    2: (2.81517, 93.1729, 7.7241, 2.667, 16.6936, 1.729998),
    3: (2.92296, 86.1126, 14.7844, 2.0, 17.3607, 1.741335),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, 1.33381e-06, -8.54803e-08, 1.08211e-10, -2.00256e-13, 1.48509e-16),
    8: (-0.823923, -4.33923e-06, -1.20321e-07, -2.01564e-10, 5.88066e-13, 7.31048e-16),
    17: (0.0, 2.5183e-07, 1.55279e-08, -2.19074e-10, 7.93288e-13, -7.6205e-16),
    18: (0.0, 1.03252e-05, 1.42481e-08, 7.23515e-11, -3.67521e-13, 9.64012e-16),
}  # fmt: skip


def rows(d30, d36, d45, d51, d53):
    """Surfaces 1 to 53: radius (0 is flat), thickness, index."""
    return [
        (88.7944, 4.5, 1.84666),  # 1
        (45.9626, 12.8771, None),
        (77.0797, 8.6715, 1.85883),
        (163.472, 0.2, None),
        (45.373, 2.5, 1.87071),  # 5
        (23.6546, 6.3446, None),
        (23.7138, 2.6, 1.5856),
        (12.3923, 14.5372, None),
        (95.546, 3.7855, 1.5168),
        (-134.4612, 5.1256, None),  # 10
        (-325.8763, 3.305, 1.61997),
        (-43.4901, 0.9183, None),
        (248.4747, 7.4155, 1.437),
        (-22.5871, 1.871, None),
        (-26.5668, 1.5, 1.86966),  # 15
        (337.8895, 4.1681, None),
        (-44.3584, 6.9609, 1.80755),
        (-21.6268, 2.6365, None),
        (1780.1727, 14.2724, 1.497),
        (-40.9877, 9.4968, None),  # 20
        (108.8396, 8.4945, 1.92286),
        (-858.8144, 0.2, None),
        (39.2005, 12.9581, 1.92286),
        (82.8484, 14.9168, None),
        (294.6946, 3.3766, 1.80809),  # 25
        (36.7418, 12.8302, None),
        (-35.2147, 10.0, 1.77047),
        (139.0289, 19.6515, None),
        (-137.8137, 11.3787, 1.85451),
        (-44.7466, d30, None),  # 30
        (188.746, 6.3746, 1.7725),
        (-188.746, 48.0328, None),
        (-59.5413, 1.5, 1.5927),
        (59.5413, 3.2755, None),
        (70.2059, 7.7506, 1.497),  # 35
        (-48.4799, d36, None),
        (29.467, 5.8313, 1.673),
        (67.726, 2.0769, None),
        (0.0, 0.2, None),
        (35.4647, 1.5, 1.5168),  # 40
        (19.2528, 27.3738, None),
        (-25.7965, 1.5, 1.738),
        (-729.2663, 1.4225, None),
        (169.0588, 8.3124, 1.437),
        (-29.993, d45, None),  # 45
        (71.645, 7.5288, 1.497),
        (-71.645, 1.0715, None),
        (58.4954, 1.8, 1.738),
        (31.3404, 3.2266, None),
        (36.8094, 9.8723, 1.437),  # 50
        (-86.0448, d51, None),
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
lens = build(table, epd=epd, angle=67.2101)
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
