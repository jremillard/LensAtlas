"""Camera lens, 13 elements, 14.42 mm, f/3.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 3.99446

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, 1.44108e-06, 0.0),
    6: (0.0, 1.44389e-05, 1.22266e-07),
    14: (0.0, 0.000170402, 1.61644e-06),
    16: (0.0, -8.3786e-05, 3.14354e-07),
    24: (0.0, 3.17288e-06, -1.72491e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (31.9608, 1.0, 1.84666),  # 1
    (20.4321, 5.6882, 1.772),
    (409.9525, 1.0644, None),
    (401.629, 0.85, 1.91082),
    (9.7821, 3.9654, None),  # 5
    (-24.9005, 1.0, 1.694),
    (31.5645, 0.15, None),
    (20.338, 1.9991, 1.94595),
    (130.772, 14.9577, None),
    (10.4356, 2.1189, 1.70154),  # 10
    (19.5283, 0.15, None),
    (9.9763, 0.5, 1.90366),
    (6.4991, 2.3793, 1.512),
    (12.9735, 2.2636, None),
    (0.0, 3.5, None),  # 15
    (17.0523, 3.1893, 1.5425),
    (-10.1879, 0.5, 1.78472),
    (-16.0374, 3.1, None),
    (18.5254, 0.6, 1.8061),
    (10.9853, 4.3231, None),  # 20
    (-17.0297, 0.6, 1.8061),
    (-32.9561, 2.2873, None),
    (131.4028, 3.8636, 1.81),
    (-34.0204, 14.949, None),  # 24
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
lens = build(ROWS, angle=39.9647)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
