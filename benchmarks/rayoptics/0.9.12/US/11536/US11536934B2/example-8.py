"""US11536934B2/example-8: camera lens, 15 elements, 22 mm, f/1.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 22 / 1.42
HALF_FIELD = 44.52

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (65.579, 1.5, (1.497, 81.6)),  # 1
    (23.0, 12.46, None),
    (-662.124, 1.8, (1.437, 95.1)),
    (28.061, 9.97, None),
    (-50.605, 2.0, (1.80809, 22.8)),  # 5
    (381.347, 7.33, (1.88202, 37.2)),
    (-40.191, 5.0, None),
    (62.149, 3.88, (2.00069, 25.5)),
    (3570.991, 2.0, None),
    (100.0, 10.0, (1.437, 95.1)),  # 10
    (-40.0, 2.0, (1.64769, 33.8)),
    (26.371, 4.0, None),
    (34.786, 10.0, (1.55032, 75.5)),
    (-36.672, 0.0, None),
    (0.0, 2.0, None),  # 15: stop
    (41.2, 3.0, (1.95906, 17.5)),
    (100.0, 1.5, (1.69369, 23.7)),
    (26.956, 10.4, None),
    (65.399, 1.5, (1.81328, 19.9)),
    (34.046, 4.7, (1.72916, 54.7)),  # 20
    (-123.693, 4.4, None),
    (111.407, 1.5, (1.90366, 31.3)),
    (51.623, 5.9, (1.497, 81.6)),
    (-61.553, 6.18, None),
    (-60.532, 1.5, (1.497, 81.6)),  # 25
    (-2000.0, 9.0, None),
    (0.0, 1.6, (1.5168, 64.2)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 6.43021e-07, 7.39214e-11, -5.57224e-12, 0.0),
    25: (0.0, -6.56028e-05, 1.75805e-07, 1.95029e-10, -7.55772e-13),
    26: (0.0, -4.27544e-05, 1.79627e-07, 0.0, 0.0),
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
# From surface 26, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[25:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
