"""US9829681B2/embodiment-2: camera lens, 13 elements, 46.39 mm, f/3.5. RayOptics 0.9.12.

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
EPD = 46.39 / 3.5
HALF_FIELD = 16.41

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (50.507, 2.92, (1.6968, 55.5)),  # 1
    (-75.65, 0.15, None),
    (21.575, 3.84, (1.6968, 55.5)),
    (-35.587, 1.3, (1.84666, 23.8)),
    (70.999, 0.93, None),  # 5
    (96.332, 1.0, (1.91082, 35.3)),
    (14.817, 2.09, None),
    (-16.805, 1.1, (1.8061, 40.9)),
    (17.099, 2.51, (1.84666, 23.8)),
    (-31.752, 8.47, None),  # 10
    (0.0, 1.38, None),  # 11: stop
    (-90.127, 1.81, (1.6968, 55.5)),
    (-23.402, 0.2, None),
    (33.635, 2.89, (1.6968, 55.5)),
    (-17.086, 1.2, (1.76192, 26.5)),  # 15
    (-56.766, 1.24, None),
    (-43.867, 1.47, (1.84666, 23.8)),
    (-21.654, 1.0, (1.6968, 55.5)),
    (46.687, 13.43, None),
    (39.884, 5.75, (1.58313, 59.4)),  # 20
    (-23.659, 3.35, None),
    (-14.126, 1.24, (1.84666, 23.8)),
    (-42.348, 16.08, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (0.0, 2.69015e-05, 1.37498e-07, -7.75918e-10, 6.57048e-12),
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
