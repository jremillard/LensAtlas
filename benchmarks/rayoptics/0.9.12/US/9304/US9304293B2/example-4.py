"""Camera lens, 4 elements, 1.115 mm, f/2.88. RayOptics 0.9.12.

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
EPD = 0.387153

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18
    1: (1.4539, -0.724831, 5.42784, -9.58421, -133.157, 0.0, 2636.4, 0.0, -37332.1, 0.0, 224055.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-100.86, 1.64973, 2.31647, 0.0, 44.976, 0.0, -1971.83, 0.0, 12390.4, 0.0, 249476.0, 0.0, 955310.0, 0.0, -25972800.0, 0.0, -357101000.0),
    5: (-35.0689, 0.0, -0.367584, 0.0, -30.5948, 0.0, 593.69, 0.0, -5982.07, 0.0, 33128.8, 0.0, -93123.1, 0.0, 104191.0, 0.0, 0.0),
    8: (3.08075, 0.0, -1.31342, 0.0, -4.36704, 0.0, 35.2088, 0.0, -127.175, 0.0, 100.962, 0.0, 254.701, 0.0, -305.267, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.463, 0.1392, 1.56587),  # 1
    (0.0, 0.205, 1.5169),
    (0.0, 0.05, 1.56494),
    (0.7131, 0.1934, None),
    (1.0165, 0.0733, 1.56587),  # 5
    (0.0, 0.1, 1.5169),
    (0.0, 0.1489, 1.51617),
    (1.9846, 0.0851, None),
    (0.0, 0.4, 1.4714),
    (0.0, 0.0337, None),  # 10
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
# From surface 8, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[7:-1])
lens = build(ROWS, angle=32.1768)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
