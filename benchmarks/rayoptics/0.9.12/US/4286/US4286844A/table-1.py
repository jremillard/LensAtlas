"""US4286844A/table-1: Nagler wide-field eyepiece. RayOptics 0.9.12."""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import RayPkg, trace

D_NM = 587.5618
CROWN, FLINT = (1.620, 60.3), (1.717, 29.5)

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 14.0, None),  # stop, the eye pupil
    (-75.6, 8.4, CROWN),
    (-12.7, 1.5, FLINT),
    (-25.2, 0.5, None),
    (52.9, 16.8, CROWN),
    (-25.2, 1.5, FLINT),
    (-52.9, 0.5, None),
    (29.9, 8.4, CROWN),
    (75.6, 40.5, None),
    (-23.5, 1.5, CROWN),
    (14.0, 3.8, FLINT),
    (37.6, 0.0, None),
]


def build():
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=2.0)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=45.0, flds=[0, 35, 45])
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if i == 1:
            sm.set_stop()
    opm.update_model()
    return opm


opm = build()
first_order = opm["analysis_results"]["parax_data"].fod


def petzval_radius():
    total, before = 0.0, 1.0
    for ifc, gap in zip(opm["seq_model"].ifcs[1:-1], opm["seq_model"].gaps[1:]):
        after = gap.medium.rindex(D_NM)
        total += (after - before) / (before * after) * ifc.profile_cv
        before = after
    return abs(1 / total)


def astigmatic_difference(fld):
    """Distance along the axis between the two foci, from Coddington's equations."""
    fld.aim_info = trace.aim_chief_ray(opm, fld, D_NM)
    ray = RayPkg(*trace.trace_base(opm, [0.0, 0.0], fld, D_NM))
    sagittal, tangential = trace.trace_coddington_fan(opm, ray, foc=0.0)
    return abs(tangential - sagittal)


fields = opm["optical_spec"]["fov"].fields
print(json.dumps({
    "f": first_order.efl,
    "petzval": petzval_radius(),
    "astig35": float(astigmatic_difference(fields[1])),
    "astig45": float(astigmatic_difference(fields[2])),
}))
