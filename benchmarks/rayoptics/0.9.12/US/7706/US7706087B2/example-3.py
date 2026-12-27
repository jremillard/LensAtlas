"""US7706087B2/example-3: camera lens, 8 elements, 51.6 mm, f/1.44. RayOptics 0.9.12.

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
EPD = 51.6 / 1.44
HALF_FIELD = 23.08

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (45.6058, 5.5, (1.772499, 49.6)),  # 1
    (296.7518, 0.1, None),
    (29.117, 5.5, (1.882997, 40.76)),
    (39.4902, 1.6, None),
    (73.068, 1.6, (1.647689, 33.79)),  # 5
    (18.4729, 9.3, None),
    (0.0, 7.7, None),  # 7: stop
    (-18.3644, 1.8, (1.784696, 26.29)),
    (342.0979, 6.5, (1.804, 46.57)),
    (-30.5985, 0.2, None),  # 10
    (9394.486, 4.5, (1.834807, 42.71)),
    (-43.3481, 0.1, None),
    (-123.7741, 0.1, (1.55281, 37.63)),
    (-123.7741, 4.5, (1.772499, 49.6)),
    (-48.5167, 38.502008, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -2.7219e-06, 7.4832e-10, -2.5366e-12),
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
