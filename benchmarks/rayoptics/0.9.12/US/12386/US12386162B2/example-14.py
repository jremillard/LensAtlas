"""US12386162B2/example-14: camera lens, 13 elements, 36.5 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 36.5 / 1.85
HALF_FIELD = 30.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-328.51209, 3.0, (1.71736, 29.6)),  # 1
    (30.62735, 8.724, None),
    (862.45645, 3.0, (1.48749, 70.3)),
    (57.42336, 4.0, (1.94595, 18)),
    (141.6317, 0.1, None),  # 5
    (44.98135, 7.5, (1.603, 65.4)),
    (5539.3174, 5.241, None),
    (41.3481, 6.0, (1.7725, 49.6)),
    (-119.73719, 0.2, None),
    (28.4748, 8.0, (1.59319, 67.9)),  # 10
    (-45.24565, 1.5, (1.6727, 32.2)),
    (19.20206, 5.399, None),
    (0.0, 6.366, None),  # 13: stop
    (0.0, 3.0, None),
    (-23.51305, 1.0, (1.6727, 32.2)),  # 15
    (-129.15388, 0.457, None),
    (-103.44705, 3.0, (1.77377, 47.2)),
    (-39.20704, 0.417, None),
    (131.40567, 5.0, (1.59319, 67.9)),
    (-48.12075, 0.5, None),  # 20
    (-100.0, 6.0, (1.59319, 67.9)),
    (-26.83541, 0.5, None),
    (102.68371, 3.0, (1.94595, 18)),
    (106.30512, 6.996, None),
    (-28.73049, 1.5, (1.64769, 33.7)),  # 25
    (-98.04242, 7.0, None),
    (0.0, 1.6, (1.5168, 64.1)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -1.74572e-06, -1.86902e-09, 3.70243e-12, -5.65794e-15),
    17: (0.0, -4.49752e-06, -4.35264e-08, 1.70129e-10, -7.71012e-13),
    18: (0.0, 1.06552e-05, 0.0, 0.0, 0.0),
    25: (0.0, 6.97711e-06, 8.30426e-09, -3.04728e-11, -2.65514e-15),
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
# From surface 26, the last one with power.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(thickness for _, thickness, _ in ROWS[25:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
