"""US7885013B2/example-10: nine-element compact zoom at five positions. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618

POSITIONS = [  # focal length, F-number, half field, d3, d8, d14, d17
    (5.09, 3.24, 40.56, 0.3, 15.75, 2.98, 4.59),
    (8.84, 4.3, 23.745, 3.56, 11.28, 9.27, 3.47),
    (15.45, 5.17, 13.8, 9.14, 7.52, 13.44, 4.02),
    (28.06, 5.65, 7.685, 16.53, 4.79, 15.87, 4.24),
    (49.11, 6.02, 4.44, 21.35, 1.64, 17.67, 3.91),
]

ASPHERES = {  # K, A4, A6, A8, A10, A12
    3: (0.0, 7.76723e-06, -5.17775e-09, -3.05628e-11, 3.05364e-13, -1.22198e-15),
    4: (0.0, 5.918e-05, -2.71411e-06, 2.98672e-08, -2.27323e-10, 0.0),
    5: (0.0, 2.01e-04, 7.54437e-06, -3.08734e-07, 1.5641e-08, -8.56105e-10),
    8: (0.0, -2.82631e-04, -6.23538e-06, 4.00871e-07, -1.47767e-08, 2.95296e-10),
    10: (0.0, -4.86039e-04, -8.24264e-06, 6.6118e-07, -7.89566e-08, 2.77593e-09),
    11: (0.0, 3.02859e-04, -7.10097e-06, 1.24832e-06, -1.31994e-07, 5.25802e-09),
    15: (0.0, 5.85e-05, -1.20206e-06, -7.7418e-28, 0.0, 0.0),
    16: (0.0, 2.70961e-05, -2.27806e-06, 3.88946e-28, 0.0, 0.0),
}


def rows(d3, d8, d14, d17):
    """Radius (0 is flat), thickness, (index, Abbe number); surfaces 1 to 21."""
    return [
        (26.057, 0.9, (1.92286, 20.88)),
        (20.324, 3.8, (1.58913, 61.14)),
        (-90.043, d3, None),
        (-228.052, 0.8, (1.85135, 40.1)),
        (6.471, 3.38, None),
        (-49.444, 1.78, (1.94595, 17.98)),
        (-13.033, 0.7, (1.7432, 49.34)),
        (-200.0, d8, None),
        (0.0, 0.0, None),  # 9, stop
        (6.084, 3.32, (1.59201, 67.02)),
        (-14.229, 0.14, None),
        (8.776, 1.88, (1.497, 81.54)),
        (-6.821, 0.39, (1.61293, 37.0)),
        (4.07, d14, None),
        (22.34, 2.72, (1.52542, 55.78)),
        (-16.652, 0.0, None),
        (0.0, d17, None),
        (0.0, 0.4, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.37, None),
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
        if number == 9:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius, cc=conic, coefs=[0.0, *terms]  # starts with r^2
            )
    opm.update_model()
    return opm


out = {}
for i, (focal, f_number, angle, *spaces) in enumerate(POSITIONS, start=1):
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{i}"] = lens["analysis_results"]["parax_data"].fod.efl
    # Cut after surface 16, the last one with power: the back focus in air.
    out[f"bf_{i}"] = build(table[:16], focal / f_number, angle)["analysis_results"]["parax_data"].fod.bfl
    if i == 1:
        fld = lens["optical_spec"]["fov"].fields[1]
        fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
        ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
        out["ih_1"] = abs(float(ray[-1][0][1]))
print(json.dumps(out))
