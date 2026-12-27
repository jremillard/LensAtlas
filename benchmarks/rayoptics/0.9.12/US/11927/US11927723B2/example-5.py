"""US11927723B2/example-5: wide-angle lens, 8 elements, 10.259 mm, f/2.06. RayOptics 0.9.12.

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
EPD = 10.259 / 2.06
HALF_FIELD = 68.572

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (12.908, 3.2, (1.5316, 55.8)),  # 1
    (29.617, 2.56, None),
    (-96.09, 7.0, (1.91082, 35.3)),
    (9.308, 5.32, None),
    (-10.762, 2.5, (1.95906, 17.5)),  # 5
    (-9.795, 9.08, None),
    (0.0, 5.2, None),  # 7: stop
    (9.205, 3.22, (1.497, 81.5)),
    (-21.833, 1.95, None),
    (591.493, 3.02, (1.497, 81.5)),  # 10
    (-6.666, 1.0, (2.001, 29.1)),
    (-19.583, 4.69, None),
    (58.15, 3.85, (1.5316, 55.8)),
    (-7.163, 1.14, None),
    (-9.145, 2.04, (1.5316, 55.8)),  # 15
    (113.38, 2.37, None),
    (0.0, 1.0, (1.51633, 64.1)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -4.99983e-05, 1.03483e-07, -1.26594e-08, 3.49551e-11),
    13: (0.0, -1.33407e-03, -2.82553e-05, 0.0, 0.0),
    15: (0.0, 1.61637e-03, -1.05133e-05, 0.0, 0.0),
    16: (0.0, -1.49039e-03, 1.5462e-05, 0.0, 0.0),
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
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[15:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
