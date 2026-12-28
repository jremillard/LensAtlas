"""US9007703B2/example-5: camera lens, 9 elements, 40 mm, f/2.87. RayOptics 0.9.12.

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
EPD = 40 / 2.87
HALF_FIELD = 20.504

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (39.0832, 3.5, (1.882997, 40.76)),  # 1
    (289.4752, 1.5, (1.51633, 64.14)),
    (13.0001, 12.5, None),
    (39.0426, 6.1, (1.699998, 48.08)),
    (-14.3688, 1.5, (1.581439, 40.75)),  # 5
    (193.6469, 2.5, None),
    (0.0, 8.0, None),  # 7: stop
    (-36.6799, 1.4, (1.755199, 27.51)),
    (46.3094, 1.7, None),
    (-75.9583, 3.3, (1.729157, 54.68)),  # 10
    (-28.3466, 0.24, None),
    (54.4214, 3.9, (1.729157, 54.68)),
    (-36.7891, 2.0, None),
    (-134.952, 1.6, (1.804, 46.57)),
    (44.8591, 1.0, None),  # 15
    (95.5721, 3.6, (1.72, 41.98)),
    (-56.128, 39.8, None),
]

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, 0.0, -4.37302e-09),
    13: (0.1778, 0.0, 0.0),
    15: (-0.2335, 0.0, 0.0),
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
