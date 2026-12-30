"""Wide-angle lens, 3 elements, 1 mm, f/2.8. RayOptics 0.9.12.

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
EPD = 0.357723

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.587, -0.000183382, -8.43488e-05, 0.0, 0.0),
    2: (-0.409, 0.1987, -0.336079, -0.0247935, -0.000752185),
    5: (16.317, 0.0942936, 0.0214734, 0.0182138, -0.0849038),
    6: (0.0, 0.145045, -0.00148681, -0.00124179, 2.79708e-05),
    7: (0.0, 0.0505761, -0.0323424, -0.000313264, -0.00209067),
    8: (0.0, 0.0801524, 0.0149181, -0.000172602, 9.04664e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (10.186, 0.38, 1.5311),  # 1
    (0.811, 0.61, None),
    (0.0, 0.07, None),
    (0.0, 0.04, None),
    (6.128, 1.06, 1.5311),  # 5
    (-1.09, 0.13, None),
    (6.366, 0.95, 1.5311),
    (-1.516, 1.433913, None),  # 8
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
lens = build(ROWS, angle=80.3)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
