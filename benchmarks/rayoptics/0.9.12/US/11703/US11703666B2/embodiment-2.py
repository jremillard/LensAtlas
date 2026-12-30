"""Wide-angle lens, 6 elements, 5.335 mm, f/1.6. RayOptics 0.9.12.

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
EPD = 3.33437

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.5057, -0.0056702, 0.0003103, -1.0347e-05, 1.5386e-07),
    2: (-2.7781, 0.0026087, -0.00016268, 2.1555e-05, -7.3796e-07),
    6: (0.0, -9.8803e-05, -3.2297e-06, 1.9857e-07, -8.7236e-09),
    7: (0.0, 0.00026671, -6.0984e-06, 4.9488e-07, -1.3612e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.78, 1.0, 1.8411),  # 1
    (2.943, 2.333, None),
    (-21.774, 4.93, 1.8081),
    (-11.651, 0.608, None),
    (0.0, 2.848, None),  # 5
    (22.292, 3.16, 1.592),
    (-7.88, 0.15, None),
    (33.098, 3.25, 1.603),
    (-8.0, 0.7, 1.7618),
    (26.023, 0.15, None),  # 10
    (19.336, 2.65, 1.618),
    (-26.047, 1.0, None),
    (0.0, 0.9, 1.5163),
    (0.0, 6.321, None),  # 14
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
lens = build(ROWS, angle=59.07)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
