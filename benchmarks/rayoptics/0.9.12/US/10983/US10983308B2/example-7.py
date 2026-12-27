"""US10983308B2/example-7: camera lens, 4 elements, 3.38 mm, f/2.01. RayOptics 0.9.12.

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
EPD = 3.38 / 2.01
HALF_FIELD = 36.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.9999, 1.95, (1.7725, 49.5)),  # 1
    (1.5584, 1.45, None),
    (0.0, 0.2, None),  # 3: stop
    (-4.5501, 2.0, (1.59282, 68.7)),
    (-2.9057, 0.1, None),  # 5
    (4.8916, 1.6, (1.94595, 18)),
    (3.0, 2.9, (1.55332, 71.7)),
    (-3.1877, 3.2484, None),
    (0.0, 0.7, (1.5168, 64.1)),
    (0.0, 0.1, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.134662, 7.86035e-03, -9.30686e-03, 6.81086e-03),
    8: (-0.69191, 3.98207e-03, -4.17633e-05, -5.17118e-06),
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
# From surface 8, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[7:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
