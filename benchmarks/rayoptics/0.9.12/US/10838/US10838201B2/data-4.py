"""US10838201B2/data-4: camera lens, 15 elements, 51.09 mm, f/1.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 51.09 / 1.24
HALF_FIELD = 22.95

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (62.022, 9.4, (1.804, 46.58)),  # 1
    (-73.65, 1.2, (1.68893, 31.07)),
    (43.632, 0.2, None),
    (36.292, 7.5, (2.001, 29.13)),
    (306.885, 0.5, None),  # 5
    (82.008, 1.2, (1.65412, 39.68)),
    (21.343, 7.45, None),
    (-226.135, 1.34, (1.66565, 35.64)),
    (34.586, 5.56, (1.95375, 32.32)),
    (200.51, 2.0, None),  # 10
    (0.0, 2.0, None),  # 11: stop
    (-206.999, 9.5, (1.59522, 67.74)),
    (-20.984, 1.29, (1.738, 32.26)),
    (105.525, 0.44, None),
    (66.67, 7.29, (1.76385, 48.51)),  # 15
    (-39.441, 1.28, (1.65412, 39.68)),
    (151.359, 1.4, None),
    (229.711, 7.1, (1.883, 40.8)),
    (-47.868, 0.3, None),
    (77.851, 8.5, (1.883, 40.8)),  # 20
    (-42.153, 1.2, (1.59551, 39.24)),
    (49.261, 6.5, None),
    (-68.406, 1.2, (1.66565, 35.64)),
    (44.331, 6.8, (1.854, 40.38)),
    (-213.325, 16.85, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -1.18603e-06, -3.97854e-09, 1.11659e-11, -1.80729e-14, 1.15111e-17),
    18: (0.0, -4.85779e-06, 3.34976e-08, -1.52805e-10, 4.34636e-13, -2.58798e-16),
    19: (0.0, -1.85392e-06, 1.25294e-08, -1.28774e-11, -3.75332e-14, 3.47067e-16),
    25: (0.0, 6.09163e-06, -2.63325e-08, 1.09898e-10, -2.20659e-13, 1.78857e-16),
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
