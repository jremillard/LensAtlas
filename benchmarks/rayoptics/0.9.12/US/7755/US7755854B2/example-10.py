"""US7755854B2/example-10: miniature camera lens, 4 elements, 3.87 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.87 / 2.88
HALF_FIELD = 30.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.05, None),  # 1: stop
    (2.844, 0.73, (1.5318, 56)),
    (-3.673, 0.21, None),
    (6.996, 0.45, (1.583, 30)),
    (1.676, 0.38, None),  # 5
    (645.499, 0.94, (1.5318, 56)),
    (-1.527, 0.68, None),
    (-53.467, 0.51, (1.5318, 56)),
    (1.654, 0.4, None),
    (0.0, 0.1, (1.5163, 64.1)),  # 10
    (0.0, 0.51, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.55924, -2.08976e-02, -6.68657e-03, -1.59126e-02, 0.0, 0.0),
    3: (-7.39959, -3.67768e-02, 2.65599e-02, -3.03052e-02, 0.0, 0.0),
    4: (17.32, -8.8625e-02, 7.14097e-02, -2.32201e-02, 0.0, 0.0),
    5: (-1.67439, -5.81163e-02, 4.31558e-02, -6.87337e-03, -1.63073e-03, 0.0),
    6: (30.0, 2.16515e-02, 3.36649e-03, 1.83147e-02, -5.45106e-03, 0.0),
    7: (-4.30385, -7.12375e-02, 4.15501e-02, -1.55104e-03, 5.50078e-03, -2.58759e-04),
    8: (30.0, -1.669e-01, 5.75819e-02, 4.08086e-04, -4.29096e-03, 7.17894e-04),
    9: (-7.43804, -9.50717e-02, 2.57742e-02, -5.09659e-03, 6.7332e-04, -5.84e-05),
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
