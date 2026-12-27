"""US10983308B2/example-1: camera lens, 4 elements, 3.39 mm, f/2. RayOptics 0.9.12.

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
EPD = 3.39 / 2
HALF_FIELD = 36.52

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (24.8595, 1.25, (1.6779, 55.5)),  # 1
    (2.9826, 6.05, None),
    (0.0, 0.2, None),  # 3: stop
    (3.8074, 2.2, (1.59282, 68.7)),
    (-13.9388, 0.1, None),  # 5
    (4.9105, 2.4, (1.55332, 71.7)),
    (-3.6033, 0.6, (1.82115, 24.1)),
    (14.5391, 3.3558, None),
    (0.0, 0.7, (1.5168, 64.1)),
    (0.0, 0.1, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-1.75927, -1.52095e-03, 1.79405e-04, -2.78274e-04, 4.2634e-05, -4.20364e-06),
    7: (-0.384102, 3.30925e-02, -1.52283e-02, 5.35031e-03, -1.10531e-03, 8.11179e-05),
    8: (11.5789, 2.01859e-02, -5.08517e-03, 1.79353e-03, -3.23303e-04, 1.37551e-05),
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
