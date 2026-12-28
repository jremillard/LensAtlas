"""US9841586B2/example-1: camera lens, 7 elements, 25.875 mm, f/1.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 25.875 / 1.76
HALF_FIELD = 22.6837

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (21.8257, 5.317, (1.90366, 31.3)),  # 1
    (66.5137, 2.0578, None),
    (96.7428, 2.0, (1.52996, 55.8)),
    (9.1284, 11.4976, None),
    (0.0, 3.5147, None),  # 5: stop
    (-25.3844, 1.2, (1.6355, 23.9)),
    (83.3449, 0.7252, None),
    (55.2884, 4.8843, (1.72916, 54.7)),
    (-17.1009, 0.15, None),
    (35.67, 5.9863, (1.52996, 55.8)),  # 10
    (-22.1954, 1.9, None),
    (-149.8045, 2.0, (1.6355, 23.9)),
    (12.6184, 9.059, None),
    (48.7106, 6.0779, (1.84666, 23.8)),
    (-35.3499, 11.43, None),  # 15
    (0.0, 4.2, (1.5168, 64.2)),
    (0.0, 1.000149, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 1.95207e-05, -9.8121e-08, 2.7145e-10, 0.0, 0.0),
    4: (0.0, 1.69672e-06, 9.39629e-08, -5.08386e-09, 0.0, 0.0),
    6: (0.0, -1.15216e-04, 5.29641e-08, -2.99237e-10, 0.0, 0.0),
    10: (0.0, 1.38272e-05, -9.10686e-08, 1.0282e-09, -5.48203e-12, 0.0),
    11: (0.0, 1.7202e-05, 1.5135e-07, 0.0, 0.0, 0.0),
    12: (0.00000000000000228019, 6.80547e-06, -5.02168e-07, 4.09336e-09, -1.25341e-11, 2.28019e-15),
    13: (-0.636846, 2.38781e-05, -8.31023e-07, 6.38516e-09, -2.15468e-11, 0.0),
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
