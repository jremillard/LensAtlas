"""US9618731B2/data-1: wide-angle lens, 6 elements, 2.43 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.43 / 2.88
HALF_FIELD = 52.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.88, 0.6, (1.7725, 49.6)),  # 1
    (3.498, 1.49, None),
    (11.931, 0.45, (1.6935, 53.2)),
    (2.392, 1.3, None),
    (20.368, 1.06, (1.883, 40.8)),  # 5
    (-9.883, 1.0, None),
    (0.0, 1.65, None),  # 7: stop
    (11.069, 1.92, (1.59201, 67)),
    (-3.26, 0.1, None),
    (8.907, 2.1, (1.48749, 70.2)),  # 10
    (-4.778, 0.41, (1.95906, 17.5)),
    (-28.415, 2.45, None),
    (0.0, 0.2, (1.51633, 64.1)),
    (0.0, 1.07, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, -6.00733e-04, 4.04176e-04, -1.37712e-04),
    8: (0.0, -3.41536e-03, 9.91319e-05, 0.0),
    9: (0.0, 2.90439e-03, -3.07623e-05, 2.69479e-05),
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
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[11:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
