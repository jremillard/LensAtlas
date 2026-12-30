"""Camera lens, 6 elements, 15.378 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 9.61125

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (15.535, -0.00015916, -1.165e-06, 7.0513e-08, -3.9764e-09, 1.2477e-10, -2.3456e-12, 2.3156e-14, -9.4202e-17, 0.0),
    3: (5.5114, -0.00014318, -2.5156e-06, 3.4268e-07, -2.6001e-08, 1.1316e-09, -2.722e-11, 2.7022e-13, 1.1422e-15, -3.1389e-17),
    13: (4.3009, -0.0028584, 9.23e-05, 3.3162e-06, -1.8944e-06, 3.1786e-07, -3.0783e-08, 1.7802e-09, -5.6882e-11, 7.8442e-13),
    14: (140.51, -0.0031288, 6.3162e-05, 1.3332e-05, -3.4145e-06, 4.29e-07, -3.2315e-08, 1.4577e-09, -3.6217e-11, 3.8169e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -11.331, None),  # 1
    (32.916, 4.0, 1.8017),
    (20.326, 7.331, None),
    (0.0, 0.05, None),  # 4: stop
    (20.0, 4.0, 1.6204),  # 5
    (-20.0, 0.07, None),
    (9.966, 3.479, 1.6204),
    (-63.805, 0.0, None),
    (-63.805, 3.286, 1.7552),
    (7.08, 1.157, None),  # 10
    (11.797, 2.06, 1.7995),
    (28.359, 2.489, None),
    (-11.067, 1.2, 1.5806),
    (-61.773, 0.5, None),
    (0.0, 0.5, 1.5233),  # 15
    (0.0, 0.9, None),
    (0.0, 0.5, 1.5168),
    (0.0, 0.3, None),  # 18
]


def build(table, epd=EPD, angle=0.0, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[4]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[12]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
lens = build(ROWS, angle=17.19)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
