"""US8767307B2/table-10: wide-angle lens, 5 elements, 1 mm, f/7.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 546.074  # nm
OBJECT_DISTANCE = 9.7064
STOP = 1
EPD = 1 / 7.13
HALF_FIELD = 59.7

ROWS = [  # radius (0 is flat), thickness, index at the e line
    (0.0, 0.0162, None),  # 1: stop
    (0.0, 0.5824, 1.77621),
    (-1.0505, 0.0194, None),
    (-2.4612, 0.2588, 1.69417),
    (-1.9696, 0.0194, None),  # 5
    (5.0054, 0.1294, 1.93429),
    (1.5479, 0.7026, 1.73234),
    (-1.0435, 0.0194, None),
    (-1.8151, 0.2135, 1.53336),
    (3.4045, 0.1132, None),  # 10
    (0.0, 0.3883, 1.51825),
    (0.0, 0.0647, None),
    (0.0, 0.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-101.6619, -3.5827e-03, 8.1097e-01, -2.2443e-01),
    9: (-4.6873, 5.2855e-01, -7.2987e-01, 5.351e-01),
}  # fmt: skip


def build(angle, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
        sm.add_surface([radius, thickness, glass] if glass else [radius, thickness])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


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


lens = build(HALF_FIELD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
# The half field is the angle of the chief ray. The same ray is traced with the object at
# infinity. A close object point would be placed with the paraxial entrance pupil, and its
# chief ray has another angle.
out["ih"] = chief_ray_height(build(HALF_FIELD))
print(json.dumps(out))
