"""US11262563B2/example-4: camera lens, 8 elements, 20.875 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 20.875 / 2.06
HALF_FIELD = 33.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (27.56995, 0.53, (1.68695, 30.67)),  # 1
    (12.47933, 2.4, (1.883, 39.22)),
    (50.00116, 1.0, None),
    (0.0, 5.681, None),  # 4: stop
    (-12.44672, 0.52, (1.74304, 27.33)),  # 5
    (13.26214, 3.909, (1.883, 39.22)),
    (-46.78914, 0.2, None),
    (25.16512, 4.889, (1.86251, 41.75)),
    (-17.68381, 1.173, None),
    (-31.75573, 2.57, (1.5176, 63.5)),  # 10
    (-95.58334, 6.2, None),
    (-11.29951, 0.61, (1.62477, 35.52)),
    (-62.36522, 0.15, None),
    (219.94552, 1.65, (1.48749, 70.24)),
    (0.0, 1.548, None),  # 15
    (0.0, 1.3, (1.5168, 64.2)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    8: (0.0, 2.7557228e-06, 7.4158631e-08, 5.9431542e-09, -1.0827947e-10, 1.2249662e-12, -1.9477283e-14, 4.4573666e-16, -4.0477453e-18, 1.1441942e-20),
    9: (0.0, 1.6407358e-04, -3.3873613e-07, -1.9873992e-09, 3.1430137e-10, -6.350909e-12, 6.4091825e-14, -2.6494196e-16, 1.4342811e-18, -1.187938e-20),
    10: (0.0, 1.655967e-04, 7.1339155e-08, 6.8406721e-10, 4.1755449e-11, 8.0023031e-13, -3.2454279e-15, -3.0471935e-17, -2.2505804e-19, -1.7600906e-22),
    11: (0.0, 2.0372456e-05, 1.4728684e-06, -7.2302917e-09, 6.4601048e-11, 1.82657e-13, 2.2127411e-15, 1.3090126e-17, 6.1942496e-19, -9.3692243e-21),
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
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[13:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
