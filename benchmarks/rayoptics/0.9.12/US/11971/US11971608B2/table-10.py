"""Camera lens, 7 elements, 8.48 mm. RayOptics 0.9.12.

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
EPD = 2.14156

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-2.8731, 0.00082291, -5.3435e-05, 1.1864e-06, -1.3089e-08, 7e-11),
    2: (-1.6468, 0.0016216, -9.343e-05, 2.7586e-06, -3.5852e-08, 3.2e-10),
    9: (0.1015, 1.1305e-05, -4.7788e-08, -9.7165e-09, 2.1142e-10, -2.4942e-12),
    12: (40.9213, 0.00045921, 4.5781e-06, -2.938e-07, 2.2168e-08, -5.8381e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (5.57, 1.74, 1.81),  # 1
    (3.5, 6.9, None),
    (80.0, 0.95, 1.49),
    (11.2, 1.54, 1.88),
    (20.3, 3.6, None),  # 5
    (0.0, 1.48, None),
    (25.3, 2.0, 1.62),
    (-15.3, 0.2, None),
    (10.0, 3.9, 1.62),
    (-37.5, 2.1, 1.76),  # 10
    (5.8, 3.3, 1.74),
    (35.2, 2.7, None),
    (0.0, 0.55, 1.52),
    (0.0, 2.5, None),
    (0.0, 0.4, 1.52),  # 15
    (0.0, 1.1899, None),  # 16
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
lens = build(ROWS, angle=34.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
