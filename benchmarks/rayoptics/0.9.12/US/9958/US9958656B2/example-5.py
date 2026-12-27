"""US9958656B2/example-5: wide-angle lens, 15 elements, 7.14 mm, f/2.88. RayOptics 0.9.12.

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
EPD = 7.14 / 2.88
HALF_FIELD = 57.55

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (36.7, 2.7, (1.72916, 54.68)),  # 1
    (20.15, 4.1, None),
    (14.942, 3.0, (1.8061, 40.88)),
    (8.2, 10.91, None),
    (-227.722, 1.15, (1.437, 95.1)),  # 5
    (15.631, 4.26, None),
    (19.849, 2.5, (1.90366, 31.32)),
    (27.152, 13.83, None),
    (29.117, 3.9, (1.59201, 67.02)),
    (210.15, 10.9, None),  # 10
    (0.0, 1.3, None),  # 11: stop
    (-35.0, 0.7, (1.90366, 31.32)),
    (737.351, 0.7, None),
    (72.356, 2.58, (1.8081, 22.76)),
    (-21.327, 0.1, None),  # 15
    (-26.277, 0.7, (2.00069, 25.46)),
    (-159.667, 7.52, None),
    (16.485, 3.07, (1.497, 81.61)),
    (85.137, 0.56, None),
    (21.018, 0.88, (1.804, 46.58)),  # 20
    (11.64, 7.6, (1.437, 95.1)),
    (-469.436, 1.64, None),
    (19.119, 5.65, (1.437, 95.1)),
    (-23.719, 0.16, None),
    (-91.441, 0.85, (1.762, 40.1)),  # 25
    (16.671, 4.89, (1.437, 95.1)),
    (-25.734, 1.0, (1.6935, 53.18)),
    (-48.831, 14.64, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.87, -4.22008e-05, 1.06985e-08, 1.45621e-10, -2.92798e-13, 8.89833e-17),
    4: (-0.993, -9.9146e-06, -1.95061e-07, 4.81517e-10, 1.77213e-12, -1.1735e-14),
    9: (0.0, 7.27856e-05, 2.56753e-07, 3.06925e-09, 2.16181e-11, 0.0),
    10: (0.0, 8.86512e-05, 4.4181e-07, 2.62029e-09, 7.10308e-11, 0.0),
    18: (0.0, 1.48528e-05, 1.33867e-07, -4.05494e-09, 8.36545e-11, 0.0),
    19: (0.0, 5.16313e-05, 3.27973e-07, -8.59119e-09, 1.30893e-10, 0.0),
    28: (0.0, 7.70411e-05, 2.71596e-07, 1.75599e-09, -1.87686e-11, 1.80787e-13),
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
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
