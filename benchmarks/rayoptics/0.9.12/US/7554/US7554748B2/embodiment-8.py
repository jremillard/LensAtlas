"""US7554748B2/embodiment-8: four-element zoom at three positions. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

D_NM = 587.5618

POSITIONS = {  # focal length, F-number, half field, d4, d9
    1: (4.5, 3.2, 32.0, 4.76, 4.84),
    2: (6.75, 4.1, 22.5, 2.05, 6.37),
    3: (9.0, 5.0, 17.5, 0.7, 7.9),
}

ASPHERES = {  # K, A4, A6, A8, A10
    1: (0, 1.15675e-02, -1.16425e-04, -3.24721e-05, 0),
    2: (0, 7.47586e-04, 3.00777e-03, -1.37112e-04, 0),
    3: (0, -3.50463e-02, -5.53384e-04, 3.35231e-04, -1.33377e-05),
    4: (0, -3.23489e-02, 3.34311e-04, 2.88355e-04, -2.43154e-05),
    6: (0, -2.09496e-03, 8.67809e-04, -2.62228e-04, 0),
    7: (0, 2.32639e-02, -3.93391e-03, -1.51304e-03, 0),
    8: (0, 1.1557e-01, -4.823e-02, 1.327e-02, -3.08836e-03),
    9: (0, 1.0723e-01, -2.475e-02, 7.96645e-03, -9.37044e-04),
}


def rows(d4, d9):
    """Radius (0 is flat), thickness, (index, Abbe number); surfaces 1 to 11."""
    return [
        (-21.628, 0.4, (1.6583, 57.26)),
        (4.137, 1.03, None),
        (4.686, 0.49, (1.80518, 25.36)),
        (6.332, d4, None),
        (0.0, 0.4, None),  # stop
        (2.242, 1.54, (1.65113, 55.89)),
        (-10.049, 0.24, None),
        (-3.334, 0.4, (1.84666, 23.62)),
        (-18.833, d9, None),
        (0.0, 0.4, (1.52308, 58.57)),
        (0.0, 1.0, None),
    ]


def focal_length(table, epd, angle):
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
        if number == 5:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod.efl


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    out[f"f_{position}"] = focal_length(rows(*spaces), focal / f_number, angle)
print(json.dumps(out))
