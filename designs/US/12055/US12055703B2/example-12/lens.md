# Eyepiece for an electronic viewfinder, 5 elements, 22.57 mm

- lens: US12055703B2/example-12
- source: US12055703B2
- example: Example 12, in text.md
- type: viewfinder eyepiece
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 22.57
- half_field_deg: 12.71
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece for an electronic viewfinder from the patent "Observation optical system and image
display apparatus having the same" by CANON KABUSHIKI KAISHA. It has 5 lens elements. One or more of
its lenses are thin Fresnel lenses, which keeps it light. The lenses move together to set the sight
of the user.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0 from surface 1.
- Stop: surface 13.
- Aperture: 4.2 mm diameter at the stop.
- Field: object heights up to 4.99.
- No image: the light leaves at -1, 0 and +1 diopters, as if from a point (minus) or toward a point
  (plus) at 1 m in front of the eye; 1 m behind it. The last surface is the pupil of the eye.

| position | d4 | d10 |
|---|---|---|
| 1 | 4.392 | 5.259 |
| 2 | 5.24 | 4.411 |
| 3 | 5.927 | 3.724 |

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.51680/64.2 | 5 | plane-parallel plate |
| 2 | infinity | 1.8825 | air | 4.95 |  |
| 3 | infinity | 1.5 | 1.48749/70.4 | 4.65 |  |
| 4 | 25.8763 | d4 | air | 4.5 | Fresnel surface, asphere |
| 5 | -4.657 | 1.4986 | 1.74397/44.9 | 3.95 | Fresnel surface |
| 6 | -4.2025 | 2.0916 | air | 4.7 | Fresnel surface, asphere |
| 7 | -5.5419 | 2 | 1.68190/31.3 | 4.65 | asphere |
| 8 | 16.0227 | 1.2716 | air | 5.5 |  |
| 9 | 15.117 | 1.5004 | 1.64838/55.4 | 5.7 | Fresnel surface |
| 10 | -10.6245 | d10 | air | 5.95 | Fresnel surface, asphere |
| 11 | 18.6506 | 1 | 1.56069/63.9 | 5.3 | Fresnel surface, asphere |
| 12 | infinity | 19 | air | 5.15 |  |
| 13 | infinity | 0 | air |  | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 3.26544E-04 | -2.58067E-05 | 0 |
| 6 | -0.504712 | 1.55251E-04 | 8.71566E-07 | 0 |
| 7 | -1.24408 | -1.60114E-04 | 0 | 0 |
| 10 | -2.37653 | -1.5624E-04 | 1.01492E-06 | -2.12223E-09 |
| 11 | 0 | -1.20623E-04 | 1.29036E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| dioptre_1 | convergence of the light behind the last surface | at the pupil of the eye, position 1 | -1 | 1/m | 0.1 | printed | data of Example 12 in text.md |
| f_2 | focal length | position 2 | 22.57 | mm | 0.0903 | printed | data of Example 12 in text.md |
| dioptre_2 | convergence of the light behind the last surface | at the pupil of the eye, position 2 | 0 | 1/m | 0.1 | printed | data of Example 12 in text.md |
| dioptre_3 | convergence of the light behind the last surface | at the pupil of the eye, position 3 | 1 | 1/m | 0.1 | printed | data of Example 12 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- The object is the display, on surface 1.
- Fresnel surfaces: the slopes are those of the printed curve, but the surface is flat. The height
  of the steps is printed in text.md; the steps themselves are left out here.
- Field: the real ray that passes the center of the pupil at 12.71 degrees, position 1, comes from
  the height 4.98 mm of the display. Its half diagonal is printed as 4.99 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
