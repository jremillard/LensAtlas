"""Camera lens, 4 elements, 11.344 mm, f/5.17. RayOptics 0.9.12.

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
EPD = 2.1942

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.53067, -0.0015941, 8.5255e-06, -1.3595e-05, 7.5269e-07, -1.7538e-08, 1.1111e-10),
    3: (-0.61143, -0.0027294, 5.0415e-05, -7.0192e-05, 6.1402e-06, -2.5268e-07, 2.212e-09),
    5: (-1.7096, -0.00017174, 9.6406e-06, 7.1006e-09, 5.4168e-07, -9.3055e-08, 5.7578e-09),
    6: (-3.1265, -0.00040643, 3.9021e-05, -8.1945e-06, 1.9513e-06, -2.08e-07, 9.1076e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -9.554, None),  # 1
    (3.8, 1.534, 1.4969),
    (2.553, 8.02, None),
    (0.0, 3.054, None),  # 4: stop
    (11.293, 1.824, 1.6192),  # 5
    (-7.641, 0.862, None),
    (-22.804, 1.893, 1.804),
    (-6.117, 0.0, None),
    (-6.117, 2.998, 1.6989),
    (24.974, 8.834, None),  # 10
    (0.0, 0.9, 1.5168),
    (0.0, 0.081, None),  # 12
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
lens = build(ROWS, angle=28.085)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
