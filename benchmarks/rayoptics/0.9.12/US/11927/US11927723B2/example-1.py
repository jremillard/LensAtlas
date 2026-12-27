"""US11927723B2/example-1: wide-angle lens, 7 elements, 10.197 mm, f/2.47. RayOptics 0.9.12.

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
EPD = 10.197 / 2.47
HALF_FIELD = 70.536

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (14.124, 2.3, (1.55332, 71.7)),  # 1
    (20.26, 6.75, None),
    (-143.7, 0.8, (1.58144, 40.8)),
    (7.535, 11.88, None),
    (3213.533, 1.0, (1.7725, 49.6)),  # 5
    (-15.743, 4.09, None),
    (0.0, 4.11, None),  # 7: stop
    (11.989, 1.63, (1.53775, 74.7)),
    (-20.825, 5.43, None),
    (-6.237, 0.42, (1.92286, 18.9)),  # 10
    (-512.318, 0.12, None),
    (24.845, 3.84, (1.76802, 49.2)),
    (-51.714, 0.1, None),
    (9.398, 3.17, (1.85135, 40.1)),
    (4174.072, 2.37, None),  # 15
    (0.0, 1.0, (1.51633, 64.1)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 1.23948e-04, -1.33403e-06, 0.0),
    2: (0.0, 2.82836e-04, -2.77424e-06, 1.95302e-08),
    13: (0.0, -1.03701e-03, 8.02917e-06, 0.0),
    14: (0.0, -5.64284e-04, -3.65221e-06, 0.0),
    15: (0.0, -5.71632e-04, 5.2769e-06, 0.0),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(
    osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD], is_wide_angle=True
)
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
