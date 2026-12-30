"""Camera lens, 7 elements, 8.747 mm, f/1.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 6.11611

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-0.53113605, -0.00042107345, -6.9731615e-06, 1.1549888e-07, 2.0080863e-09, -3.6623246e-11, 0.0, 0.0),
    4: (0.0, -0.00023102037, -6.416034e-06, 1.7943526e-07, -1.6392336e-09, 3.6189266e-12, -1.4070865e-13, 0.0),
    12: (-0.012427523, -0.00049831571, -6.7817037e-08, -1.1911453e-06, 5.0151701e-08, -8.0812494e-10, -4.3578279e-13, -2.2631205e-15),
    13: (-0.0065785585, -0.00060498027, -3.4634122e-05, -2.0940365e-07, -1.2417232e-08, -1.001868e-10, -6.1758119e-12, -7.2364914e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-21.21013, 1.0, 1.5168),  # 1
    (9.21712, 4.214, None),
    (1334.20589, 1.797, 1.8062),
    (-13.93507, 1.441, None),
    (0.0, 4.044, None),  # 5
    (36.31558, 3.898, 1.497),
    (-7.51041, 0.75, 1.7888),
    (-9.83729, 0.1, None),
    (94.3137, 0.75, 1.7888),
    (8.49507, 3.547, 1.816),  # 10
    (-25.81637, 0.155, None),
    (9.18881, 2.497, 1.693),
    (5.46502, 2.707, None),
    (0.0, 0.4, 1.5168),
    (0.0, 3.191, None),  # 15
    (0.0, 0.5, 1.5168),
    (0.0, 0.55, None),  # 17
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
lens = build(ROWS, angle=30.35)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
