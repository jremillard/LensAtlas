"""US9235025B2/example-3: camera lens, 10 elements, 55.42 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 55.42 / 1.45
HALF_FIELD = 21.33

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (55.053, 5.48, (1.854, 40.4)),  # 1
    (-177.868, 1.44, None),
    (-89.439, 1.3, (1.80809, 22.8)),
    (104.212, 0.74, None),
    (83.91, 5.52, (1.883, 40.8)),  # 5
    (-91.963, 0.48, None),
    (199.53, 3.16, (1.80809, 22.8)),
    (-75.997, 1.6, (1.7725, 49.6)),
    (32.008, 11.19, None),
    (0.0, 1.5, None),  # 10: stop
    (262.122, 5.01, (1.804, 46.6)),
    (-26.706, 1.2, (1.69895, 30.1)),
    (64.679, 8.08, None),
    (-15.491, 1.5, (1.85478, 24.8)),
    (-61.957, 6.35, (1.883, 40.8)),  # 15
    (-20.907, 0.15, None),
    (134.693, 5.51, (1.854, 40.4)),
    (-54.17, 40.24, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, 2.13244e-06, -2.33779e-09, 5.23767e-12, -4.15074e-15, 0.0),
    9: (0.0, 2.14399e-06, -1.36148e-08, 1.72068e-10, -7.81277e-13, 1.01527e-15),
    18: (0.0, 1.02853e-06, 1.97165e-09, -4.66405e-12, 4.24595e-15, 0.0),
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
