"""Camera lens, 9 elements, 35.863 mm, f/1.45. RayOptics 0.9.12.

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

POSITIONS = {  # entrance pupil diameter, from F/10, not given, d5, d9, d17
    1: (3.58629, 7.33876, 8.6685, 38.02747),
    2: (3.57577, 6.24871, 8.45049, 39.33553),
    3: (3.52661, 1.07866, 7.41648, 45.53958),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (391.0348, -9.8206e-06, -6.0717e-09, 3.3023e-11),
}  # fmt: skip


def rows(d5, d9, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (254.9621, 2.0, 1.804),  # 1
        (36.2067, 10.25, None),
        (-397.1159, 15.85, 1.5168),
        (42.6798, 10.5, 1.816),
        (-107.3694, d5, None),  # 5
        (0.0, 0.0, None),
        (43.7683, 10.3, 1.882997),
        (-62.1001, 2.0, 1.71736),
        (68.9057, d9, None),
        (0.0, 6.0, None),  # 10
        (-28.852, 2.3, 1.84666),
        (116.7762, 2.0, None),
        (-316.315, 2.5, 1.7433),
        (-1000.0, 5.0, 1.7481),
        (-44.0819, 0.1, None),  # 15
        (325.3134, 7.85, 1.7481),
        (-32.4616, d17, None),  # 17
    ]


def build(table, epd=1.0, angle=0.0, distance=1e10):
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
epd, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, epd=epd)
out["f_1"] = focal_length(lens)
lens = build(table, epd=epd, angle=31.61)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
