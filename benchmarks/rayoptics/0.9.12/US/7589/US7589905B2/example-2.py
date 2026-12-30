"""Wide-angle lens, 17 elements, 17.2 mm, f/4.02. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 4.27861

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-1.03337, -3.0161e-06, -1.75946e-10, 2.83614e-12, -2.07198e-14),
    32: (0.0, 1.378e-05, 1.89914e-08, -3.65199e-12, 3.56919e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (55.4116, 4.5, 1.78472),  # 1
    (34.9965, 8.63, None),
    (46.3673, 4.0, 1.74949),
    (26.2458, 10.13, None),
    (44.517, 3.5, 1.58312),  # 5
    (16.1517, 10.09, None),
    (109.1269, 9.12, 1.65411),
    (-35.806, 2.8, 1.497),
    (22.495, 6.88, None),
    (24.0261, 6.99, 1.65411),  # 10
    (-37.837, 1.8, 1.60311),
    (14.9686, 1.88, None),
    (23.1685, 4.84, 1.62588),
    (-56.8406, 0.63, None),
    (-28.8248, 1.2, 1.834),  # 15
    (1501.6599, 0.2, None),
    (33.932, 3.77, 1.51742),
    (-24.8489, 2.88, None),
    (0.0, 2.07, None),
    (-50.9991, 1.0, 1.834),  # 20
    (33.8538, 0.15, None),
    (17.6293, 2.91, 1.5927),
    (-92.1092, 0.2, None),
    (35.1209, 1.0, 1.834),
    (11.0695, 5.79, 1.497),  # 25
    (-25.4903, 4.43, None),
    (-14.9581, 1.2, 1.834),
    (-119.6868, 0.15, None),
    (145.0957, 8.92, 1.497),
    (-17.5215, 0.15, None),  # 30
    (-56.4604, 5.0, 1.58312),
    (-27.6583, 50.092946, None),  # 32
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
lens = build(ROWS, angle=62.9)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
