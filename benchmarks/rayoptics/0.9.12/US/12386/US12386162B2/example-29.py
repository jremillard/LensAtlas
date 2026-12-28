"""US12386162B2/example-29: camera lens, 11 elements, 85 mm, f/1.85. RayOptics 0.9.12.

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
EPD = 85 / 1.85
HALF_FIELD = 14.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-75.54007, 2.5, (1.6727, 32.2)),  # 1
    (-147.5455, 0.3, None),
    (88.89576, 4.5, (1.94595, 18)),
    (118.01688, 0.648, None),
    (127.59306, 6.0, (1.804, 46.6)),  # 5
    (-246.54425, 0.1, None),
    (47.61283, 6.0, (1.59282, 68.6)),
    (67.76235, 0.2, None),
    (40.0, 10.476, (1.59282, 68.7)),
    (-185.31557, 2.5, (1.6727, 32.2)),  # 10
    (26.38137, 6.867, None),
    (0.0, 21.713, None),  # 12: stop
    (-28.70718, 1.5, (1.64769, 33.7)),
    (-336.87946, 1.5, None),
    (97.83173, 5.0, (1.77377, 47.2)),  # 15
    (-54.59764, 1.5, None),
    (-87.32308, 4.5, (1.497, 81.6)),
    (-32.94421, 13.783, None),
    (3326.0574, 4.0, (1.94595, 18)),
    (-105.25167, 4.274, None),  # 20
    (-57.51449, 2.0, (1.64769, 33.7)),
    (111.93382, 12.435, None),
    (0.0, 2.0, (1.5168, 64.1)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, 4.61985e-06, 4.41333e-09, -1.50995e-11, 2.98769e-14),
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
# From surface 22, the last one with power.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(thickness for _, thickness, _ in ROWS[21:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
