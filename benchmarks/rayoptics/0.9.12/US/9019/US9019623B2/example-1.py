"""US9019623B2/example-1: camera lens, 8 elements, 36.17 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 36.17 / 1.45
HALF_FIELD = 21.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (31.767, 4.7, (1.755, 52.3)),  # 1
    (108.05, 0.15, None),
    (16.733, 5.01, (1.804, 46.6)),
    (25.973, 0.2, None),
    (27.72, 1.35, (1.69895, 30.1)),  # 5
    (10.424, 6.27, None),
    (37.345, 1.1, (1.60342, 38)),
    (25.375, 2.73, None),
    (0.0, 3.2, None),  # 9: stop
    (-94.514, 2.5, (1.5176, 63.5)),  # 10
    (45.548, 0.45, None),
    (0.0, 6.72, (1.883, 40.8)),
    (-11.174, 1.2, (1.76182, 26.5)),
    (-124.5, 4.99, (1.883, 40.8)),
    (-20.516, 17.0, None),  # 15
    (0.0, 2.8, (1.5168, 64.2)),
    (0.0, 3.131758, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    10: (-1.0, 1.4267934e-03, -1.6625706e-03, 7.1056683e-04, -9.1063817e-05, -6.7671475e-05, 3.1530346e-05, -2.7404199e-06, -1.2148981e-06, 2.9053673e-07, 6.3508375e-09, -7.9573382e-09, 4.5951622e-10, 9.3989975e-11, -9.7762088e-12, -4.3352953e-13, 7.1170331e-14, 2.5581917e-16, -1.6083703e-16),
    11: (-1.0, 1.4075342e-03, -1.5407051e-03, 7.2833847e-04, -1.3764849e-04, -3.4723387e-05, 2.1553742e-05, -2.4723865e-06, -6.0987942e-07, 1.7824931e-07, -3.5081942e-09, -3.6689473e-09, 3.806084e-10, 2.1235855e-11, -5.4237286e-12, 1.6515932e-13, 2.1078707e-14, -1.6918406e-15, 3.4763829e-17),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
