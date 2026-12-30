"""Miniature camera lens, 7 elements, 2.11 mm, f/2.03. RayOptics 0.9.12.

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
EPD = 1.02444

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-15.7143, 0.0014937, -0.00011693, -1.8411e-05, 2.0288e-06, -3.565e-08),
    2: (-0.7464, -0.0032329, 0.0076079, -0.00027588, 0.00046373, 2.1724e-05),
    3: (0.1046, -0.0076148, -0.0079015, -0.00068173, -0.011196, 0.0),
    4: (0.9574, 0.0074919, -0.0049231, -0.01601, -0.011759, 0.0),
    5: (10.9167, -0.0080901, -0.015741, -0.021667, 0.0076736, 0.0),
    6: (-94.9612, 0.0069734, -0.01245, 0.0020846, -0.0060933, 0.0),
    8: (0.9452, -0.0062444, 0.005944, 0.0, 0.0, 0.0),
    9: (1.1908, -0.021869, 0.019168, 0.015521, -0.0050512, 0.0),
    10: (-99.0, -0.1137, 0.030064, -0.018145, -0.0091474, 0.0),
    11: (-22.0533, -0.071998, 0.056598, -0.02547, 0.0046465, 0.0),
    12: (-99.0, -0.025884, 0.0050096, 0.0022823, -0.00083308, 0.0),
    13: (-3.5365, -0.0086622, -0.011872, 0.00039628, 0.0004655, 0.0),
    14: (0.1774, 0.00897, -0.032449, 0.01029, -0.00077537, 0.0),
    15: (0.0, -0.054442, 0.006113, -0.00019948, -1.0546e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.2453, 0.25, 1.54),  # 1
    (1.2079, 1.8678, None),
    (1.6718, 0.3134, 1.55),
    (2.5746, 0.3149, None),
    (-5.5839, 0.268, 1.67),  # 5
    (-12.247, 0.161, None),
    (0.0, -0.142, None),
    (2.3856, 0.551, 1.55),
    (-2.7296, 0.5635, None),
    (5.0904, 0.26, 1.67),  # 10
    (2.7874, 0.3295, None),
    (6.8995, 1.2782, 1.54),
    (-1.6911, 0.3939, None),
    (-2.1459, 0.25, 1.67),
    (6.8585, 0.8408, None),  # 15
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
lens = build(ROWS, angle=72.4)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
