"""US10551599B2/embodiment-11: camera lens, 12 elements, 33.13 mm, f/1.4. RayOptics 0.9.12.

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
EPD = 33.13 / 1.4
HALF_FIELD = 33.15

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (320.116, 2.8, (1.51633, 64.1)),  # 1
    (41.977, 5.78, None),
    (174.176, 2.3, (1.51823, 58.9)),
    (39.095, 14.53, None),
    (83.274, 4.44, (1.7725, 49.6)),  # 5
    (-395.333, 6.26, None),
    (57.067, 5.14, (1.7725, 49.6)),
    (-200.681, 8.71, None),
    (607.365, 6.47, (1.7725, 49.6)),
    (-28.883, 1.5, (1.65412, 39.7)),  # 10
    (57.419, 4.23, None),
    (0.0, 7.82, None),  # 12: stop
    (-19.812, 1.6, (1.80518, 25.4)),
    (162.417, 4.9, (1.83481, 42.7)),
    (-75.797, 0.2, None),  # 15
    (-470.465, 6.6, (1.7725, 49.6)),
    (-32.806, 0.2, None),
    (-154.187, 6.32, (1.7725, 49.6)),
    (-34.95, 1.0, None),
    (102.297, 3.0, (1.497, 81.5)),  # 20
    (101.091, 5.83, None),
    (-132.679, 1.17, (1.497, 81.5)),
    (-107.749, 28.47, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (4.82454, 1.27386e-05, 2.4658e-09, -1.63965e-11, 1.16481e-14),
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
