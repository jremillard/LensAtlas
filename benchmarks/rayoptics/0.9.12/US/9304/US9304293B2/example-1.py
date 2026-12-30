"""Camera lens, 3 elements, 1.151 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.399653

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18
    1: (1.65918, -0.787366, 5.83475, -12.3052, -142.136, 0.0, 3029.96, 0.0, -35745.1, 0.0, 143968.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-56.5823, 0.628068, 3.00129, 0.0, 77.4543, 0.0, -1995.21, 0.0, 8848.1, 0.0, 168638.0, 0.0, 264918.0, 0.0, -17517400.0, 0.0, -19987600.0),
    5: (-30.0, 0.0, -1.58845, 0.0, -29.9162, 0.0, 586.01, 0.0, -5968.98, 0.0, 33553.0, 0.0, -91225.6, 0.0, 93035.5, 0.0, 0.0),
    6: (-7.56873, 0.0, -0.851293, 0.0, -7.78094, 0.0, 38.4309, 0.0, -123.938, 0.0, 122.997, 0.0, 199.08, 0.0, -624.597, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.4873, 0.119, 1.56587),  # 1
    (0.0, 0.3089, 1.5169),
    (0.0, 0.05, 1.56494),
    (0.8057, 0.1591, None),
    (1.2157, 0.3045, 1.515),  # 5
    (2.5787, 0.0851, None),
    (0.0, 0.35, 1.4714),
    (0.0, 0.0676, None),  # 8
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
# From surface 6, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[5:-1])
lens = build(ROWS, angle=30.1642)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
