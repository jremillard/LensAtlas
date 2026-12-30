"""Zoom lens, 20 elements, 16.48 to 291 mm, f/3.61 to 6.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # entrance pupil diameter, d5, d12, d21, d31, d35
    1: (4.5651, 1.3, 36.5543, 9.9515, 12.6529, 17.839274),
    2: (12.1857, 45.3108, 14.0107, 4.8856, 52.4418, 17.828038),
    3: (42.1739, 82.8571, 1.8, 1.8, 65.997, 17.820764),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, 2.23406e-05, -5.92061e-07, 4.90497e-09, -1.50741e-11, 0.0),
    9: (0.0, 5.87171e-06, -5.76131e-07, 4.84268e-09, -1.5053e-11, 0.0),
    21: (0.0, -7.05642e-06, 5.82547e-09, 9.78902e-11, -1.20622e-12, 0.0),
    27: (0.0, -2.34043e-05, 2.41225e-08, 1.51538e-09, -2.49357e-12, 0.0),
    28: (0.0, 2.38348e-05, 9.8437e-08, 9.01072e-10, 0.0, 0.0),
    31: (0.0, 1.44502e-06, -2.10702e-07, 4.22508e-09, -3.95449e-11, 1.65036e-13),
}  # fmt: skip


def rows(d5, d12, d21, d31, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (118.8841, 1.55, 1.8061),  # 1
        (70.0228, 7.4863, 1.437),
        (-2402.5913, 0.15, None),
        (80.341, 5.8476, 1.59282),
        (675.7919, d5, None),  # 5
        (485.6242, 0.9, 1.95375),
        (16.743, 5.8285, None),
        (-43.1161, 1.0, 1.59201),
        (64.4976, 0.2815, None),
        (52.7306, 5.4828, 1.75211),  # 10
        (-22.5163, 0.9, 1.72916),
        (-408.4979, d12, None),
        (0.0, 1.0, None),
        (30.9666, 3.4, 1.54072),
        (-63.5513, 0.1517, None),  # 15
        (25.0482, 3.5271, 1.497),
        (-79.0529, 0.9, 2.001),
        (92.9187, 2.9833, None),
        (-40.5363, 2.0695, 1.69895),
        (-22.8952, 0.9, 1.59201),  # 20
        (60.755, d21, None),
        (24.9347, 3.5949, 1.55032),
        (-174.0996, 0.15, None),
        (37.023, 2.8841, 1.59282),
        (-445.9978, 0.9, 2.001),  # 25
        (29.5861, 0.3434, None),
        (24.7835, 4.0436, 1.59201),
        (-48.7516, 1.5, None),
        (-410.3724, 2.091, 1.76182),
        (-54.9954, 0.9, 1.59201),  # 30
        (23.038, d31, None),
        (70.225, 0.9, 1.95375),
        (26.9449, 0.15, None),
        (26.0345, 6.2541, 1.58144),
        (-194.4494, d35, None),  # 35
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
lens = build(table, epd=epd, angle=43.14)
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
