"""Wide-angle lens, 4 elements, 2.07 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.513871

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-23.3304, 0.047508, -0.023724, 0.0073202, -0.0011078, 6.2072e-05, 0.0, 0.0),
    2: (-35.6759, 0.02304, -0.016866, 0.0085915, -0.0018247, 5.2246e-05, 1.7201e-05, 0.0),
    4: (18.9378, -0.24388, 1.8928, -20.612, 108.57, -282.29, 267.82, 0.0),
    5: (0.0, 0.15537, 0.41888, -3.1657, 11.137, -24.321, 30.163, -16.886),
    6: (0.0, 0.60416, -0.4641, 0.27616, 0.29481, -0.39695, 0.30777, -0.073135),
    7: (-3.1911, -0.16516, 0.077029, 0.047889, -0.1995, 0.17413, -0.046544, 0.0),
    8: (-3.2837, -0.29937, 0.15168, -0.13671, 0.05654, -0.0053485, -0.00079041, 0.0),
    9: (-4.9882, -0.12502, 0.032407, -0.0071373, 0.00073659, -3.126e-05, 4.5765e-07, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-4.7379, 0.5871, 1.64),  # 1
    (-3.2131, 0.6018, None),
    (0.0, 0.0889, None),
    (-7.2264, 0.7187, 1.55),
    (-0.9828, 0.2942, None),  # 5
    (-0.9562, 1.0286, 1.55),
    (-0.7466, 0.05, None),
    (1.8371, 0.5102, 1.67),
    (0.7099, 0.3105, None),
    (0.0, 0.21, 1.52),  # 10
    (0.0, 0.5527, None),  # 11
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
lens = build(ROWS, angle=48.98)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
