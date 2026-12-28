"""US9625688B2/embodiment-3: camera lens, 10 elements, 34.5 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 34.5 / 2.05
HALF_FIELD = 32.09

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (71.195, 2.0, (1.48749, 70.2)),  # 1
    (36.05, 3.76, None),
    (63.886, 4.12, (1.7725, 49.6)),
    (221.701, 11.17, None),
    (-214.904, 1.5, (1.58144, 40.8)),  # 5
    (19.706, 8.54, None),
    (37.566, 4.39, (1.883, 40.8)),
    (-77.437, 4.2, None),
    (-49.84, 3.75, (1.883, 40.8)),
    (-19.588, 1.0, (1.60342, 38)),  # 10
    (202.255, 2.4, None),
    (0.0, 2.64, None),  # 12: stop
    (98.946, 1.79, (1.72916, 54.7)),
    (-203.419, 5.7, None),
    (-15.432, 0.95, (1.68893, 31.1)),  # 15
    (-78.954, 4.52, (1.497, 81.5)),
    (-17.33, 0.2, None),
    (-104.072, 3.57, (1.58313, 59.4)),
    (-23.339, 38.29815, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    18: (0.0, -1.57839e-05, 8.94837e-09, -5.94828e-11),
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
