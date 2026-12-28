"""US12386162B2/example-23: camera lens, 11 elements, 51.08 mm, f/1.86. RayOptics 0.9.12.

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
EPD = 51.08 / 1.86
HALF_FIELD = 23.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-52.31571, 2.5, (1.6727, 32.2)),  # 1
    (167.47695, 3.5, (1.94595, 18)),
    (223.17328, 4.121, None),
    (-82.0739, 4.0, (1.72916, 54.6)),
    (-45.42951, 0.1, None),  # 5
    (38.12626, 6.0, (1.804, 46.6)),
    (-3600.2835, 1.699, None),
    (27.04928, 5.0, (1.59319, 67.9)),
    (41.33566, 1.5, (1.64769, 33.7)),
    (20.6876, 5.718, None),  # 10
    (0.0, 12.216, None),  # 11: stop
    (-22.93194, 2.5, (1.497, 81.6)),
    (-17.98615, 0.5, None),
    (-17.23374, 1.1, (1.6727, 32.2)),
    (-49.04852, 1.5, None),  # 15
    (279.7574, 6.0, (1.75501, 51.2)),
    (-26.0059, 7.322, None),
    (-221.46549, 2.5, (1.94595, 18)),
    (-230.39803, 0.0, None),
    (0.0, 10.724, None),  # 20
    (-38.50025, 1.9, (1.64769, 33.7)),
    (-110.45885, 7.0, None),
    (0.0, 1.6, (1.5168, 63.9)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -1.19548e-06, -9.73538e-10, 3.0315e-12, -5.31839e-15),
    16: (0.0, -1.22099e-06, -9.91302e-09, 8.68866e-11, -1.19726e-13),
    17: (0.0, 5.66916e-06, 2.7245e-09, -8.54602e-12, 1.63651e-13),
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
