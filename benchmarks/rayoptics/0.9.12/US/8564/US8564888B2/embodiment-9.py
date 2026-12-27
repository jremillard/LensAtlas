"""US8564888B2/embodiment-9: seven-element zoom at three positions. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618

POSITIONS = {  # focal length, F-number, half field, d3, d9, d11, d13
    1: (4.538, 3.339, 36.312, 4.526, 0.863, 1.028, 1.714),
    2: (7.64, 4.651, 21.178, 2.251, 0.766, 3.465, 1.655),
    3: (12.88, 5.209, 12.323, 0.195, 4.061, 2.347, 1.526),
}

ASPHERES = {  # K, A4, A6, A8
    1: (-55.536, -9.0598e-03, 1.14637e-03, -5.5175e-05),
    2: (-5.943, 0, 0, 0),
    3: (3.375, -8.51272e-03, 1.43185e-03, -6.70214e-05),
    4: (-2.992, 1.71186e-02, -1.00737e-03, 4.64173e-04),
    5: (-0.989, 8.39214e-03, -8.19252e-04, 2.03175e-04),
    7: (0.788, 5.33856e-03, -1.80989e-03, -4.20069e-04),
    9: (1.499, 6.20768e-03, -5.6449e-04, -1.23795e-04),
    10: (958794.047, 1.75804e-03, 1.99109e-03, -4.76253e-04),
    11: (-0.095, 3.52958e-03, 1.43329e-03, -3.48716e-04),
    12: (-0.216, 0, 0, 0),
    13: (-0.637, 4.61435e-04, -1.26973e-04, -1.09864e-06),
}


def rows(d3, d9, d11, d13):
    """Radius (0 is flat), thickness, (index, Abbe number); surfaces 1 to 15."""
    return [
        (-19.3192, 0.4988, (1.76802, 49.24)),
        (3.7522, 0.4683, (1.63387, 23.38)),
        (11.3663, d3, None),
        (2.6413, 0.8593, (1.6935, 53.21)),
        (-9.2555, 0.1569, None),
        (0.0, 0.1202, None),  # stop
        (6.3775, 0.6959, (1.76802, 49.24)),
        (-17.746, 0.4046, (1.84666, 23.78)),
        (2.576, d9, None),
        (-2150.7307, 0.4011, (1.58913, 61.14)),
        (8.3413, d11, None),
        (-7.5498, 0.9821, (1.82114, 24.06)),
        (-4.0253, d13, None),
        (0.0, 0.3796, (1.51633, 64.14)),
        (0.0, 0.4, None),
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
        if number == 6:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius, cc=conic, coefs=[0.0, *terms]  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    # Without the plate, the paraxial focus is the back focus in air.
    out[f"bf_{position}"] = first_order(build(rows(*spaces)[:13], focal / f_number, angle)).bfl
    if position == 1:
        fld = lens["optical_spec"]["fov"].fields[1]
        fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
        ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
        out["ih_1"] = abs(float(ray[-1][0][1]))
print(json.dumps(out))
