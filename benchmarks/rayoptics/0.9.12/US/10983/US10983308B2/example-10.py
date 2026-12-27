"""US10983308B2/example-10: camera lens, 5 elements, 5.46 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 5.46 / 2.06
HALF_FIELD = 39.7951

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1000.0, 1.0, (1.587, 59.6)),  # 1
    (5.1317, 6.0139, None),
    (0.0, 0.2748, None),  # 3: stop
    (-1000.0, 3.5, (1.55332, 71.7)),
    (-4.3378, 0.9757, None),  # 5
    (-90.7972, 0.7, (1.84666, 23.8)),
    (16.6306, 0.3, None),
    (13.0829, 3.0, (1.61997, 63.8)),
    (-7.6425, 3.7354, None),
    (-5.4473, 0.7, (1.94595, 18)),  # 10
    (-10.047, 2.9001, None),
    (0.0, 0.7, (1.5168, 64.1)),
    (0.0, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 3.94416e-03, -4.3011e-04, 3.84448e-05, -2.45366e-06, 9.92399e-08, -2.21634e-09, 2.03759e-11),
    2: (-0.250448, 5.81151e-03, -4.46997e-04, 3.07892e-05, 4.87662e-06, -1.30472e-06, 1.16539e-07, -3.69489e-09),
    4: (0.0, -3.77028e-03, 9.786e-05, -1.41468e-04, 3.24402e-05, -3.88823e-06, 1.26596e-07, 3.12906e-09),
    5: (-1.56954, -1.75279e-03, -3.23482e-04, 1.03796e-04, -2.25274e-05, 2.64435e-06, -1.63109e-07, 4.04899e-09),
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
