"""US9201219B2/table-73: camera lens, 10 elements, 90.25 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 90.25 / 2.88
HALF_FIELD = 21.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1989.085, 2.5, (1.72916, 54.7)),  # 1
    (44.288, 11.69, None),
    (56.012, 7.23, (1.8045, 39.6)),
    (1118.068, 3.5, None),
    (69.627, 6.74, (1.48749, 70.4)),  # 5
    (-121.0, 6.19, None),
    (-146.248, 1.8, (1.56732, 42.8)),
    (118.599, 5.86, None),
    (0.0, 11.87, None),  # 9: stop
    (-33.941, 2.0, (1.68893, 31.2)),  # 10
    (99.993, 9.62, (1.497, 81.6)),
    (-33.716, 0.25, None),
    (51.385, 6.28, (1.75501, 51.2)),
    (-227.297, 5.5, None),
    (277.107, 1.65, (1.72342, 38)),  # 15
    (45.41, 4.94, None),
    (123.939, 5.3, (1.80518, 25.5)),
    (-71.332, 5.27, None),
    (-72.121, 1.65, (1.6727, 32.2)),
    (141.151, 68.017127, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6
    14: (0.0, 1.793e-06, -1.276e-10),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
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


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
