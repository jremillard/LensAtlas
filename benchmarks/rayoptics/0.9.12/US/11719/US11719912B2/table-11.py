"""Wide-angle lens, 6 elements, 2.11 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 0.852999

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (3.8148, 0.02791, -0.0069558, 0.00069319, -2.6318e-05, 0.0, 0.0),
    2: (-0.4096, 0.062829, 0.0086034, -0.0071324, -0.0037048, 0.00086852, 0.0),
    3: (6.0059, -0.017696, 0.0011461, -0.013451, 0.0072493, -0.001039, 0.0),
    4: (80.0, 0.01164, -0.018732, 0.022484, -0.0042434, 0.00069669, 0.0),
    6: (-1.6414, 0.0080095, 0.01039, -0.11303, 0.0, 0.0, 0.0),
    7: (0.144, -0.11718, 0.029214, -0.087733, 0.044374, -0.036616, 0.0),
    8: (8.4358, -0.23118, 0.1665, -0.17217, 0.059374, 0.028929, 0.0),
    9: (-78.0931, -0.14082, 0.14578, -0.1138, 0.060635, -0.011381, 0.0),
    10: (-24.9618, -0.011808, 0.00084195, 0.00085251, -0.0030533, 0.00097618, 0.0),
    11: (2.7631, -0.047157, 0.065693, -0.053203, 0.027786, -0.0084392, 0.0011402),
    12: (-15.7618, -0.19625, 0.031719, -0.014429, 0.0069034, -0.00084533, 0.0),
    13: (-5.3132, -0.08114, 0.02607, -0.0064182, 0.00083861, -4.3705e-05, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (8.9458, 0.7826, 1.54),  # 1
    (1.3753, 1.1685, None),
    (5.5592, 0.9895, 1.65),
    (-30.4683, 0.3951, None),
    (0.0, -0.0405, None),  # 5
    (3.2198, 0.8266, 1.55),
    (-2.3176, 0.1614, None),
    (-5.7258, 0.39, 1.67),
    (4.3035, 0.1314, None),
    (2.6581, 0.9885, 1.55),  # 10
    (-3.7067, 0.605, None),
    (2.4056, 0.5984, 1.54),
    (1.2899, 0.3249, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.5451, None),  # 15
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
lens = build(ROWS, angle=65.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
