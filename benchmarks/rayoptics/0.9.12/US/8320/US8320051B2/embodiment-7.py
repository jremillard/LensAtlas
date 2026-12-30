"""Zoom lens, 10 elements, 6.4063 to 24.0837 mm, f/3.63058 to 6.08893. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, d6, d11, d14, d18, d24
    1: (1.76454, 0.5, 9.4592, 4.2114, 0.8786, 2.617388),
    2: (3.12988, 5.5164, 4.4427, 2.8566, 2.2335, 2.635121),
    3: (3.95533, 9.4592, 0.5, 1.6, 3.4901, 2.623123),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, -7.95082e-05, 2.39014e-07, -1.79534e-09, -4.13824e-10, 0.0),
    6: (0.0, 8.42514e-05, 1.10963e-06, -3.90968e-08, 1.74792e-10, 0.0),
    12: (-0.292135, 0.000263028, -2.28617e-05, 7.86783e-06, -6.04652e-07, 3.09217e-08),
    13: (0.0, 0.000516647, 2.67263e-06, 1.92636e-06, 1.50148e-07, 0.0),
    17: (0.0, -0.00174522, -7.32413e-06, 3.88726e-07, 0.0, 0.0),
    18: (0.0, 0.00116219, 0.000121059, 8.54823e-07, 7.2934e-07, 0.0),
    21: (0.0, -4.2289e-05, 1.8988e-06, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d11, d14, d18, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (106.9043, 0.48, 1.92286),  # 1
        (17.8164, 1.5262, None),
        (0.0, 8.9389, 1.84666),
        (0.0, 0.3, None),
        (11.6156, 3.2894, 1.52996),  # 5
        (-17.6031, d6, None),
        (-27.903, 0.5, 1.90366),
        (8.2592, 0.9892, None),
        (-22.5793, 0.6, 1.5168),
        (7.4883, 1.0131, 1.94595),  # 10
        (19.5089, d11, None),
        (6.152, 1.2, 1.52996),
        (19.9264, 0.7, None),
        (0.0, d14, None),
        (4.8072, 2.8338, 1.497),  # 15
        (-25.6583, 0.4, None),
        (22.8937, 0.4, 1.58387),
        (10.3818, d18, None),
        (-40.315, 0.43, 1.92286),
        (8.8463, 2.1092, None),  # 20
        (9.9038, 1.3181, 1.52996),
        (734.1041, 4.2928, None),
        (0.0, 0.8, 1.5168),
        (0.0, d24, None),  # 24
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
lens = build(table, epd=epd, angle=34.2728)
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
