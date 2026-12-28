"""US12386162B2/example-24: camera lens, 10 elements, 51.5 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 51.5 / 1.85
HALF_FIELD = 22.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-47.29734, 2.0, (1.6727, 32.2)),  # 1
    (2331.0662, 3.67, None),
    (-71.21945, 4.0, (1.72916, 54.6)),
    (-42.49265, 0.1, None),
    (34.70954, 6.0, (1.804, 46.6)),  # 5
    (6260.9029, 0.947, None),
    (27.53256, 5.0, (1.59319, 67.9)),
    (40.45186, 1.5, (1.64769, 33.7)),
    (19.4803, 5.755, None),
    (0.0, 14.069, None),  # 10: stop
    (-21.95759, 2.5, (1.497, 81.6)),
    (-17.9799, 0.5, None),
    (-17.33726, 1.1, (1.6727, 32.2)),
    (-65.42718, 0.387, None),
    (210.98797, 6.0, (1.75501, 51.2)),  # 15
    (-24.41048, 6.646, None),
    (79.42309, 2.5, (1.94595, 18)),
    (102.63179, 8.767, None),
    (-46.77211, 1.9, (1.84666, 23.8)),
    (-182.21442, 7.0, None),  # 20
    (0.0, 1.6, (1.5168, 63.9)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -1.79931e-06, -1.35228e-09, 1.30531e-12, -3.27717e-15),
    15: (0.0, -1.14256e-06, -1.3037e-08, 1.13854e-10, -1.79669e-13),
    16: (0.0, 6.47116e-06, 6.32503e-09, -2.44521e-11, 2.46075e-13),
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
# From surface 20, the last one with power.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(thickness for _, thickness, _ in ROWS[19:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
