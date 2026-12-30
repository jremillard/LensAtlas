"""Miniature camera lens, 6 elements, 7.5 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.60417

ASPHERES = {  # surface: K, A4, A6
    1: (90.0, -0.000839451, 2.35285e-05),
    2: (-5.34082, 0.00403329, -1.66191e-05),
    3: (63.3715, 0.00267153, -0.000161664),
    4: (-5.22262, -0.00137728, 2.77794e-05),
    5: (-2.62749, -0.00955365, 0.000240785),
    6: (-5.84224, -0.006942, 0.000186444),
    8: (90.0, 0.00835122, 0.000158826),
    9: (-10.3311, 0.00342515, 0.000646597),
    10: (-3.10477, 0.00357728, 0.000157487),
    11: (-3.74031, -0.00081847, 0.000437137),
    12: (-90.0, -0.00797372, 0.000360044),
    13: (-11.9739, -0.00383591, 0.00041278),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (246.153, 1.15, 1.6968),  # 1
    (6.0, 2.75, None),
    (27.183, 1.55, 1.5924),
    (-4.038, 0.5, None),
    (5.849, 0.8, 1.80518),  # 5
    (3.626, 0.43, None),
    (0.0, 1.56, None),
    (-30.741, 1.2, 1.64),
    (-6.722, 0.59, None),
    (5.066, 1.65, 1.5924),  # 10
    (6.28, 1.37, None),
    (18.583, 1.0, 1.84666),
    (6.571, 3.451168, None),  # 13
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
lens = build(ROWS, angle=27.32)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
