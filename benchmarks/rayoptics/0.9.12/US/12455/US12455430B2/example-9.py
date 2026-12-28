"""US12455430B2/example-9: camera lens, 13 elements, 51.6 mm, f/1.85. RayOptics 0.9.12.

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
EPD = 51.6 / 1.85
HALF_FIELD = 22.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-48.06457, 2.0, (1.6727, 32.2)),  # 1
    (50.03333, 2.861, (1.94595, 18)),
    (105.0, 2.805, None),
    (-226.31231, 6.827, (1.72916, 54.6)),
    (-47.98013, 0.644, None),  # 5
    (36.6491, 0.1, (1.56093, 36.6)),
    (36.85687, 5.622, (1.804, 46.6)),
    (217.9278, 0.2, None),
    (28.49361, 7.332, (1.59319, 67.9)),
    (-161.37986, 1.5, (1.64769, 33.7)),  # 10
    (20.99038, 5.164, None),
    (0.0, 10.32, None),  # 12: stop
    (0.0, 2.7, None),
    (-23.41799, 1.1, (1.64769, 33.7)),
    (998.77224, 0.2, None),  # 15
    (85.12299, 5.0, (1.77377, 47.2)),
    (-35.29338, 2.485, None),
    (-73.80381, 6.4, (1.49782, 82.6)),
    (-23.23519, 6.356, None),
    (-177.7544, 2.927, (1.94595, 18)),  # 20
    (-63.69645, 2.0, (1.64769, 33.7)),
    (-482.01125, 2.887, None),
    (-50.20764, 1.9, (1.64769, 33.7)),
    (0.0, 10.5, None),
    (0.0, 1.6, (1.5168, 64.1)),  # 25
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -4.74106e-07, -3.40824e-10, 2.15394e-12, -1.54492e-15),
    16: (0.0, -1.95205e-06, 1.94342e-08, -8.61846e-11, -2.07763e-13),
    17: (0.0, 1.47643e-05, 2.08671e-08, 8.44852e-11, -6.9321e-13),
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[22:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
