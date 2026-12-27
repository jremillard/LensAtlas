"""US10481370B2/example-2: camera lens, 7 elements, 1 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1 / 2.88
HALF_FIELD = 38.66

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.9066, 0.0649, (1.51823, 58.82)),  # 1
    (0.462, 0.2947, None),
    (0.7074, 0.1433, (1.6968, 55.52)),
    (2.5953, 0.0135, None),
    (1.3629, 0.1541, (1.816, 46.59)),  # 5
    (-0.7481, 0.0433, (1.57501, 41.51)),
    (2.1228, 0.0973, None),
    (0.0, 0.119, None),  # 8: stop
    (-0.7083, 0.0433, (1.72825, 28.38)),
    (0.9639, 0.1244, (1.816, 46.59)),  # 10
    (-1.2224, 0.0108, None),
    (-2.0546, 0.1081, (1.77377, 47.18)),
    (-0.8955, 0.8, None),
    (0.0, 0.0508, (1.5168, 64.2)),
    (0.0, 0.0703, None),  # 15
    (0.0, 0.0378, (1.5168, 64.2)),
    (0.0, 0.0822, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, 8.04902e-01, 2.78398e+00, 5.02025e+00),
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
