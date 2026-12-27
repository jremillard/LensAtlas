"""US10481370B2/example-3: camera lens, 6 elements, 1 mm, f/2.88. RayOptics 0.9.12.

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
    (9.7931, 0.0541, (1.58913, 61.22)),  # 1
    (0.5154, 0.2811, None),
    (0.5453, 0.1514, (1.72916, 54.61)),
    (1.7533, 0.0432, None),
    (1.0662, 0.1703, (1.816, 46.59)),  # 5
    (-1.1441, 0.0432, (1.69895, 30.13)),
    (5.1348, 0.073, None),
    (0.0, 0.0757, None),  # 8: stop
    (-0.5394, 0.0432, (1.72825, 28.38)),
    (1.1332, 0.1622, (1.85135, 40.1)),  # 10
    (-0.7326, 0.8, None),
    (0.0, 0.0508, (1.5168, 64.2)),
    (0.0, 0.0703, None),
    (0.0, 0.0378, (1.5168, 64.2)),
    (0.0, 0.0352, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 1.50488e+00, 6.65086e-01, 0.0, -5.28484e+02),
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
