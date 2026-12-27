"""US9606330B2/example-2: seven-element lens with odd aspheres. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
HALF_FIELD = 30.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (96.878, 0.8, (1.48749, 70.2)),
    (6.359, 3.04, (1.755, 52.3)),
    (-349.32, 0.67, None),
    (0.0, 1.8, None),  # 4, stop
    (-10.527, 0.7, (1.62588, 35.7)),
    (7.2, 4.08, (1.72916, 54.7)),
    (-8.208, 0.6, None),
    (-6.244, 2.35, (1.58313, 59.5)),
    (-20.424, 4.5, None),
    (-45.305, 1.36, (1.84666, 23.8)),
    (97.196, 0.2, None),
    (44.184, 4.3, (1.90366, 31.3)),
    (-39.435, 6.0, None),
    (0.0, 2.8, (1.5168, 64.2)),
    (0.0, 3.376693, None),
]

ASPHERES = {  # K, then A3 to A20
    8: (-1.0,
        7.1460242e-03, -1.743534e-02, 2.2383922e-02, -1.5276262e-02, 3.1350278e-03, 2.6653659e-03, -1.9393094e-03,
        2.5998419e-04, 1.7720892e-04, -6.8579204e-05, -9.9188983e-07, 4.5920468e-06, -6.0414099e-07, -1.0345902e-07,
        2.8011243e-08, -2.2694472e-10, -4.0009448e-10, 2.8985323e-11),
    9: (-1.0,
        6.5385047e-03, -1.0741587e-02, 9.7005171e-03, -3.9909393e-03, -1.1998465e-04, 8.1445762e-04, -2.8017274e-04,
        -3.9636571e-06, 2.3185531e-05, -4.0771733e-06, -5.2082735e-07, 2.3298727e-07, -1.1418578e-08, -4.3437939e-09,
        5.8129007e-10, 1.3062657e-11, -6.2155182e-12, 3.0227519e-13),
}  # fmt: skip


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == 4:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius, cc=conic, coefs=[0.0, 0.0, *terms]  # starts with r^1
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS, 24.83 / 2.88)
# Cut after surface 13, the last one with power: the back focus in air.
out = {"f": first_order(lens).efl, "bf": first_order(build(ROWS[:13], 24.83 / 2.88)).bfl}
fld = lens["optical_spec"]["fov"].fields[1]
fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
out["ih"] = abs(float(ray[-1][0][1]))
print(json.dumps(out))
