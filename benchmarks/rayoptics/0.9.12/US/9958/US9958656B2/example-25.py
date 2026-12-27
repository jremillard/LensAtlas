"""US9958656B2/example-25: wide-angle lens, 19 elements, 6.12 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 6.12 / 2.88
HALF_FIELD = 61.22

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (33.241, 2.9, (1.72916, 54.68)),  # 1
    (26.0, 7.5, None),
    (17.155, 2.8, (1.497, 81.61)),
    (7.51, 13.77, None),
    (20.853, 1.5, (1.497, 81.61)),  # 5
    (12.391, 5.87, None),
    (-44.673, 1.15, (1.804, 46.57)),
    (20.635, 1.53, None),
    (27.042, 3.9, (1.90366, 31.32)),
    (-210.877, 16.22, None),  # 10
    (90.19, 2.22, (1.61772, 49.81)),
    (-71.803, 1.13, None),
    (39.213, 0.76, (1.7552, 27.51)),
    (12.162, 3.47, (1.6398, 34.46)),
    (351.293, 4.31, None),  # 15
    (0.0, 1.23, None),  # 16: stop
    (-108.349, 1.77, (1.497, 81.54)),
    (-19.724, 0.5, None),
    (-22.779, 0.7, (1.91082, 35.25)),
    (87.789, 0.03, None),  # 20
    (35.091, 2.96, (1.84666, 23.78)),
    (-18.968, 0.11, None),
    (-18.568, 0.7, (1.90366, 31.32)),
    (133.287, 6.06, None),
    (15.936, 3.02, (1.497, 81.54)),  # 25
    (-102.98, 0.15, None),
    (88.806, 0.71, (1.83481, 42.71)),
    (15.238, 4.52, (1.497, 81.61)),
    (-34.512, 0.1, None),
    (39.392, 5.36, (1.43875, 94.93)),  # 30
    (-13.791, 0.1, None),
    (-27.724, 0.7, (1.51823, 58.9)),
    (20.901, 4.6, (1.497, 81.54)),
    (-22.763, 0.3, None),
    (-25.93, 1.0, (1.6935, 53.18)),  # 35
    (166.59, 15.59, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-0.941, -3.74147e-05, -3.37982e-08, 2.91531e-10, -4.80009e-13, 3.03435e-16),
    4: (-0.894, 3.68214e-05, -1.9259e-07, -2.10875e-09, 2.77193e-12, 7.89439e-15),
    5: (-1.49, -1.79309e-04, 2.92455e-07, 2.35867e-09, -1.03471e-11, 1.26343e-14),
    6: (-6.014, 8.11374e-05, -3.19735e-06, 4.37848e-08, -2.6001e-10, 6.69506e-13),
    12: (0.0, -3.52582e-06, -1.35083e-08, 1.59153e-11, 1.02882e-13, 0.0),
    25: (0.0, -3.66163e-05, 7.44649e-07, 1.12731e-09, 9.37459e-11, 0.0),
    26: (0.0, 6.02042e-05, 1.04226e-06, 3.77046e-09, 1.51335e-10, 0.0),
    36: (0.0, 8.1658e-05, 2.8549e-07, -2.35708e-09, 6.5344e-11, -4.18521e-13),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(
    osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD], is_wide_angle=True
)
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
