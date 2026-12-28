"""US9880374B2/embodiment-2: 20-element zoom at three positions. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618

POSITIONS = [  # focal length, F-number, half field, d5, d8, d15
    (71.778, 4.12, 16.052, 4.477, 2.0, 10.004),
    (100.01, 4.12, 11.265, 26.116, 4.884, 7.121),
    (146.226, 4.12, 7.662, 38.094, 10.004, 2.0),
]

ASPHERES = {  # K, A4, A6, A8, A10
    22: (0.0, -8.4644e-06, -1.3698e-08, 1.9828e-10, -9.3027e-13),
    23: (0.0, 2.1489e-06, -2.695e-08, 2.2427e-10, -1.0171e-12),
}


def rows(d5, d8, d15):
    """Radius (0 is flat), thickness, (index, Abbe number); surfaces 1 to 37."""
    return [
        (137.195, 2.0, (1.8042, 46.5)),
        (53.836, 8.857, (1.497, 81.61)),
        (1361.666, 0.2, None),
        (80.735, 7.575, (1.437, 95.1)),
        (-245.237, d5, None),
        (-187.353, 1.5, (1.8, 29.84)),
        (32.151, 4.633, (1.9537, 32.32)),
        (-156.561, d8, None),
        (-1002.391, 1.2, (1.8348, 42.72)),
        (24.352, 3.225, None),
        (26.61, 4.074, (1.9212, 23.96)),
        (-101.611, 1.2, (1.8061, 40.73)),
        (35.117, 2.923, None),
        (-35.554, 1.233, (1.9004, 37.37)),
        (-570.719, d15, None),
        (59.462, 3.163, (1.9108, 35.25)),
        (-90.336, 2.0, None),
        (0.0, 8.042, None),  # 18, stop
        (32.198, 5.422, (1.497, 81.61)),
        (-31.031, 1.5, (1.9212, 23.96)),
        (41.197, 2.953, None),
        (42.146, 4.358, (1.5831, 59.46)),
        (-44.94, 7.002, None),
        (134.487, 2.649, (2.0006, 25.46)),
        (-86.916, 3.524, None),
        (49.222, 4.127, (1.8467, 23.78)),
        (-93.877, 1.0, (1.9108, 35.25)),
        (25.0, 1.805, None),
        (132.747, 1.0, (1.9108, 35.25)),
        (46.194, 9.428, None),
        (99.159, 4.553, (1.6477, 33.84)),
        (-61.91, 0.388, None),
        (221.563, 5.513, (1.497, 81.61)),
        (-26.088, 1.2, (1.6385, 55.45)),
        (56.87, 31.77, None),
        (0.0, 2.5, (1.5168, 64.2)),
        (0.0, 1.0, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == 18:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


out = {}
for i, (focal, f_number, angle, *spaces) in enumerate(POSITIONS, start=1):
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{i}"] = lens["analysis_results"]["parax_data"].fod.efl
    # Cut after surface 35, the last one with power: the back focus in air.
    out[f"bf_{i}"] = build(table[:35], focal / f_number, angle)["analysis_results"][
        "parax_data"
    ].fod.bfl
    fld = lens["optical_spec"]["fov"].fields[1]
    fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
    ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
    out[f"ih_{i}"] = abs(float(ray[-1][0][1]))
print(json.dumps(out))
