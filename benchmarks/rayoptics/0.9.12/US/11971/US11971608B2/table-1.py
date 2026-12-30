"""Camera lens, 7 elements, 8.17 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 2.07114

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-2.942, 0.0008348, -5.3243e-05, 1.1923e-06, -1.3009e-08, 2.7958e-11),
    2: (-1.8385, 0.0015784, -9.2271e-05, 2.772e-06, -3.609e-08, 4.2503e-10),
    9: (0.1271, 1.287e-05, 1.1325e-07, -6.5153e-09, 2.4474e-10, -5.7789e-12),
    12: (63.8852, 0.00041496, 4.5565e-06, -2.5358e-07, 2.1886e-08, -6.2819e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (5.76, 1.6, 1.81),  # 1
    (3.85, 7.6, None),
    (-9.33, 2.43, 1.49),
    (-51.4, 3.7, 1.88),
    (-18.2, 0.6, None),  # 5
    (0.0, -0.2, None),
    (15.7, 3.1, 1.62),
    (-26.0, 0.2, None),
    (11.5, 3.8, 1.62),
    (-19.9, 2.2, 1.76),  # 10
    (6.0, 3.0, 1.74),
    (42.4, 2.7, None),
    (0.0, 0.55, 1.52),
    (0.0, 2.5, None),
    (0.0, 0.4, 1.52),  # 15
    (0.0, 1.1, None),  # 16
]


def build(table, epd=EPD, angle=0.0, distance=1e10):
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
lens = build(ROWS, angle=34.4)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
